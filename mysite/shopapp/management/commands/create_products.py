from django.core.management import BaseCommand
from shopapp.models import Products

class Command(BaseCommand):
    """
    Creates products
    """
    def handle(self, *args, **options):
        self.stdout.write('Creating products...')
        products_name = [
            "Laptop",
            "Desktop",
            "Smartphone"
        ]

        self.stdout.write(self.style.SUCCESS('Successfully created products'))