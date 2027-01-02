
import asyncio
from datetime import datetime, timezone

from sqlalchemy import select

from app.core.database import SessionLocal, engine
from app.models import (
    Organizer,
    Venue,
    Zone,
    Event,
    TicketTier,
    EventTier,
)


async def get_or_create(session, model, filters, values):
    """Tìm bản ghi theo điều kiện; chỉ tạo mới nếu chưa tồn tại."""
    result = await session.execute(
        select(model).filter_by(**filters)
    )
    instance = result.scalar_one_or_none()

    if instance is None:
        instance = model(**filters, **values)
        session.add(instance)
        await session.flush()
        print(f"[CREATE] {model.__name__}: {filters}")
    else:
        print(f"[EXISTS] {model.__name__}: {filters}")

    return instance


async def seed_demo_data():
    async with SessionLocal() as session:
        try:
            # 1. ORGANIZERS
            organizer_hcm = await get_or_create(
                session,
                Organizer,
                {"name": "EVORA Demo Organizer HCM"},
                {"status": "approved"},
            )

            organizer_danang = await get_or_create(
                session,
                Organizer,
                {"name": "EVORA Demo Organizer Da Nang"},
                {"status": "approved"},
            )

            # 2. VENUES
            venue_hcm = await get_or_create(
                session,
                Venue,
                {
                    "organizer_id": organizer_hcm.id,
                    "name": "EVORA Demo Venue TP.HCM",
                },
                {
                    "city": "hcm",
                    "address": "Địa điểm dữ liệu mẫu, TP.HCM",
                },
            )

            venue_danang = await get_or_create(
                session,
                Venue,
                {
                    "organizer_id": organizer_danang.id,
                    "name": "EVORA Demo Venue Da Nang",
                },
                {
                    "city": "da-nang",
                    "address": "Địa điểm dữ liệu mẫu, Đà Nẵng",
                },
            )

            # 3. ZONES
            zone_names = [
                "Khu VIP",
                "Khu Standard",
                "Khu Economy",
            ]

            for venue in [venue_hcm, venue_danang]:
                for index, zone_name in enumerate(zone_names, start=1):
                    await get_or_create(
                        session,
                        Zone,
                        {
                            "venue_id": venue.id,
                            "name": zone_name,
                        },
                        {
                            "admission_type": "seated",
                            "sort_order": index,
                        },
                    )

            # 4. TICKET TIERS
            tier_configs = [
                {"name": "VIP", "color": "#F59E0B", "sort_order": 1},
                {"name": "Standard", "color": "#3B82F6", "sort_order": 2},
                {"name": "Economy", "color": "#10B981", "sort_order": 3},
            ]

            ticket_tiers = {}

            for config in tier_configs:
                tier = await get_or_create(
                    session,
                    TicketTier,
                    {"name": config["name"]},
                    {
                        "color": config["color"],
                        "sort_order": config["sort_order"],
                    },
                )
                ticket_tiers[config["name"]] = tier

            # 5. EVENTS
            events_data = [
                {
                    "organizer": organizer_hcm,
                    "venue": venue_hcm,
                    "title": "EVORA Music Night - TP.HCM",
                    "description": "Đêm nhạc hội với nhiều tiết mục biểu diễn đặc sắc.",
                    "image_path": "/media/events/event_hcm_01_concert.jpg",
                    "starts_at": datetime(2027, 2, 20, 19, 0, tzinfo=timezone.utc),
                    "prices": {
                        "VIP": 850000,
                        "Standard": 550000,
                        "Economy": 350000,
                    },
                },
                {
                    "organizer": organizer_hcm,
                    "venue": venue_hcm,
                    "title": "EVORA Food Festival - TP.HCM",
                    "description": "Lễ hội ẩm thực với nhiều món ăn và hoạt động trải nghiệm.",
                    "image_path": "/media/events/event_hcm_02_food_festival.jpg",
                    "starts_at": datetime(2027, 3, 15, 9, 0, tzinfo=timezone.utc),
                    "prices": {
                        "VIP": 500000,
                        "Standard": 300000,
                        "Economy": 150000,
                    },
                },
                {
                    "organizer": organizer_danang,
                    "venue": venue_danang,
                    "title": "EVORA Tech Conference - Da Nang",
                    "description": "Hội nghị công nghệ với các chủ đề về phần mềm và chuyển đổi số.",
                    "image_path": "/media/events/event_danang_01_conference.jpg",
                    "starts_at": datetime(2027, 2, 25, 8, 0, tzinfo=timezone.utc),
                    "prices": {
                        "VIP": 900000,
                        "Standard": 600000,
                        "Economy": 400000,
                    },
                },
                {
                    "organizer": organizer_danang,
                    "venue": venue_danang,
                    "title": "EVORA Art Exhibition - Da Nang",
                    "description": "Không gian triển lãm nghệ thuật và sáng tạo.",
                    "image_path": "/media/events/event_danang_02_art_exhibition.jpg",
                    "starts_at": datetime(2027, 3, 20, 9, 0, tzinfo=timezone.utc),
                    "prices": {
                        "VIP": 450000,
                        "Standard": 250000,
                        "Economy": 120000,
                    },
                },
            ]

            for data in events_data:
                event = await get_or_create(
                    session,
                    Event,
                    {
                        "organizer_id": data["organizer"].id,
                        "title": data["title"],
                    },
                    {
                        "venue_id": data["venue"].id,
                        "description": data["description"],
                        "image_path": data["image_path"],
                        "starts_at": data["starts_at"],
                        "status": "published",
                    },
                )
                # 6. EVENT TIERS
                for tier_name, price in data["prices"].items():
                    tier = ticket_tiers[tier_name]

                    await get_or_create(
                        session,
                        EventTier,
                        {
                            "event_id": event.id,
                            "ticket_tier_id": tier.id,
                        },
                        {
                            "price_vnd": price,
                        },
                    )

            await session.commit()
            print("\nSeed demo data completed successfully!")

        except Exception:
            await session.rollback()
            raise


async def main():
    try:
        await seed_demo_data()
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
