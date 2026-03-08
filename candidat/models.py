from django.db import models


class Candidat(models.Model):
    """Informations sur le candidat."""
    nom = models.CharField(max_length=100, verbose_name="Nom")
    prenom = models.CharField(max_length=100, verbose_name="Prénom")
    slogan = models.CharField(max_length=200, verbose_name="Slogan de campagne", blank=True)
    titre = models.CharField(max_length=200, verbose_name="Titre / Poste brigué")
    biographie = models.TextField(verbose_name="Biographie")
    vision = models.TextField(verbose_name="Vision et engagements", blank=True)
    photo = models.ImageField(upload_to='photos/', verbose_name="Photo", blank=True, null=True)
    email = models.EmailField(blank=True)
    telephone = models.CharField(max_length=20, blank=True)
    facebook = models.URLField(blank=True, verbose_name="Facebook")
    twitter = models.URLField(blank=True, verbose_name="Twitter / X")
    instagram = models.URLField(blank=True, verbose_name="Instagram")
    actif = models.BooleanField(default=True, verbose_name="Candidat actif (affiché)")

    class Meta:
        verbose_name = "Candidat"
        verbose_name_plural = "Candidats"

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    @property
    def nom_complet(self):
        return f"{self.prenom} {self.nom}"


class SecteurProgramme(models.Model):
    """Secteur du programme électoral (Éducation, Emploi, etc.)."""
    ICONE_CHOICES = [
        ('education', '🎓 Éducation'),
        ('emploi', '💼 Emploi'),
        ('sport', '⚽ Sports & Culture'),
        ('solidarite', '🤝 Solidarité'),
        ('viens', '🌱 Développement'),
        ('sante', '🏥 Santé'),
        ('securite', '🛡️ Sécurité'),
        ('infrastructure', '🏗️ Infrastructure'),
    ]
    COULEUR_CHOICES = [
        ('blue', 'Bleu'),
        ('orange', 'Orange'),
        ('green', 'Vert'),
        ('red', 'Rouge'),
        ('purple', 'Violet'),
        ('teal', 'Turquoise'),
    ]

    titre = models.CharField(max_length=100, verbose_name="Titre du secteur")
    icone = models.CharField(max_length=20, choices=ICONE_CHOICES, default='education')
    couleur = models.CharField(max_length=20, choices=COULEUR_CHOICES, default='blue')
    description = models.TextField(verbose_name="Description générale")
    ordre = models.PositiveIntegerField(default=0, verbose_name="Ordre d'affichage")
    actif = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Secteur du Programme"
        verbose_name_plural = "Secteurs du Programme"
        ordering = ['ordre']

    def __str__(self):
        return self.titre


class EngagementProgramme(models.Model):
    """Point d'engagement dans un secteur du programme."""
    secteur = models.ForeignKey(
        SecteurProgramme,
        on_delete=models.CASCADE,
        related_name='engagements',
        verbose_name="Secteur"
    )
    texte = models.CharField(max_length=300, verbose_name="Texte de l'engagement")
    ordre = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Engagement"
        verbose_name_plural = "Engagements"
        ordering = ['ordre']

    def __str__(self):
        return self.texte[:60]


class GaleriePhoto(models.Model):
    """Photo de la galerie du candidat."""
    titre = models.CharField(max_length=150, verbose_name="Titre / Légende")
    image = models.ImageField(upload_to='galerie/', verbose_name="Image")
    ordre = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Photo de galerie"
        verbose_name_plural = "Galerie Photos"
        ordering = ['ordre']

    def __str__(self):
        return self.titre


class MessageContact(models.Model):
    """Message envoyé via le formulaire de contact."""
    nom = models.CharField(max_length=100, verbose_name="Nom")
    email = models.EmailField(verbose_name="Email")
    sujet = models.CharField(max_length=200, verbose_name="Sujet")
    message = models.TextField(verbose_name="Message")
    date_envoi = models.DateTimeField(auto_now_add=True, verbose_name="Date d'envoi")
    lu = models.BooleanField(default=False, verbose_name="Lu")

    class Meta:
        verbose_name = "Message de contact"
        verbose_name_plural = "Messages de contact"
        ordering = ['-date_envoi']

    def __str__(self):
        return f"{self.nom} - {self.sujet}"
