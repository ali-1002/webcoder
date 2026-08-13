from django.db import models

class Email(models.Model):
    email = models.EmailField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.email

    class Meta:
        db_table = 'emails'
        verbose_name = 'Email'
        verbose_name_plural = 'Emails'
