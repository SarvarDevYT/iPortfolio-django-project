from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ism")
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True, verbose_name="Rasm")
    title = models.CharField(max_length=200, verbose_name="Kasb / Sarlavha")
    birthday = models.CharField(max_length=100, verbose_name="Tug'ilgan kun")
    website = models.CharField(max_length=200, verbose_name="Veb-sayt")
    phone = models.CharField(max_length=50, verbose_name="Telefon")
    city = models.CharField(max_length=100, verbose_name="Shahar")
    age = models.IntegerField(verbose_name="Yosh")
    degree = models.CharField(max_length=100, verbose_name="Daraja (Diplom)")
    email = models.EmailField(verbose_name="Email")
    freelance = models.CharField(max_length=100, verbose_name="Frilans holati")
    about_text = models.TextField(verbose_name="Men haqimda matn")
    hero_title = models.CharField(max_length=100, verbose_name="Hero sarlavhasi")
    hero_typed_items = models.CharField(
        max_length=300, 
        default="Designer, Developer, Freelancer, Photographer", 
        verbose_name="Typing effekti elementlari (vergul bilan ajrating)"
    )
    
    # Social links
    twitter = models.URLField(blank=True, null=True, verbose_name="Twitter")
    facebook = models.URLField(blank=True, null=True, verbose_name="Facebook")
    instagram = models.URLField(blank=True, null=True, verbose_name="Instagram")
    skype = models.CharField(max_length=100, blank=True, null=True, verbose_name="Skype")
    linkedin = models.URLField(blank=True, null=True, verbose_name="Linkedin")

    class Meta:
        verbose_name = "Profil"
        verbose_name_plural = "Profillar"

    def __str__(self):
        return self.name
