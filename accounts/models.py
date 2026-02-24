from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # Ajoutez des champs personnalisés si nécessaire
    USER_TYPE_CHOICES = (
        ('admin', 'Administrateur'),
        ('student', 'Étudiant'),
        ('professor', 'Professeur'),
    )
    
    user_type = models.CharField(
        max_length=20, 
        choices= USER_TYPE_CHOICES,
        default='student',
        verbose_name="User Type"
        ) 
    phone = models.CharField(
        max_length=20, 
        blank=True, 
        null=True,
        verbose_name="Phone Number"
        )
    avatar = models.ImageField(
        upload_to='avatars/', 
        blank=True, 
        null=True,
        verbose_name="Avatar"
        )
    date_of_birth = models.DateField(
        blank=True,
        null=True,
        verbose_name="Date of Birth"
        )
    address = models.TextField(
        blank=True,
        null=True,
        verbose_name="Address"
        )
    bio = models.TextField(
        blank=True,
        null=True,
        verbose_name="Biography"
        )
    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
        ordering = ['-date_joined']
    # methode pour afficher le nom complet de l'utilisateur
    def __str__(self):
        return f"{self.get_full_name()} ({self.get_user_type_display()})"
    
    # methode utilitaire pour vérifier le type d'utilisateur
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username