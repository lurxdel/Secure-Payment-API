from django.db import models
from django.conf import settings
from cryptography.fernet import Fernet
import json

class Payment(models.fields.Field):
    pass

class SecurePayment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    encrypted_card_data = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def set_card_data(self, card_data: str):
        """Encrypts card data and stores it in encrypted_card_data field."""
        cipher = Fernet(settings.FERNET_KEY)
        # We store as string in db, so decode the bytes to str
        self.encrypted_card_data = cipher.encrypt(card_data.encode('utf-8')).decode('utf-8')

    def get_card_data(self) -> str:
        """Decrypts and returns the card data."""
        if not self.encrypted_card_data:
            return ""
        cipher = Fernet(settings.FERNET_KEY)
        return cipher.decrypt(self.encrypted_card_data.encode('utf-8')).decode('utf-8')

    def __str__(self):
        return f"SecurePayment {self.id} for {self.user.username}"
