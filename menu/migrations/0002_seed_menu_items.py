from django.db import migrations


MENU_ITEMS = [
    ("Bruschetta", "7.50", "Grilled bread with garlic, tomato and basil", "Starters"),
    ("Greek Salad", "12.50", "Tomato, cucumber, olives and feta cheese", "Starters"),
    ("Lemon Chicken", "18.00", "Grilled chicken with lemon and herbs", "Mains"),
    ("Grilled Fish", "21.00", "Catch of the day with seasonal vegetables", "Mains"),
    ("Lemonade", "3.50", "Freshly squeezed lemons with mint", "Drinks"),
    ("Tiramisu", "8.00", "Classic Italian coffee dessert", "Desserts"),
]


def seed_menu(apps, schema_editor):
    MenuItem = apps.get_model("menu", "MenuItem")
    for name, price, description, category in MENU_ITEMS:
        MenuItem.objects.get_or_create(
            name=name,
            defaults={
                "price": price,
                "description": description,
                "category": category,
            },
        )


def remove_seed_menu(apps, schema_editor):
    MenuItem = apps.get_model("menu", "MenuItem")
    MenuItem.objects.filter(name__in=[item[0] for item in MENU_ITEMS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("menu", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_menu, remove_seed_menu),
    ]
