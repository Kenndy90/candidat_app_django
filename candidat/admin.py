from django.contrib import admin
from .models import Candidat, SecteurProgramme, EngagementProgramme, GaleriePhoto, MessageContact


class EngagementInline(admin.TabularInline):
    model = EngagementProgramme
    extra = 2
    fields = ('texte', 'ordre')


@admin.register(Candidat)
class CandidatAdmin(admin.ModelAdmin):
    list_display = ('nom_complet', 'titre', 'actif')
    list_editable = ('actif',)
    fieldsets = (
        ('Identité', {
            'fields': ('prenom', 'nom', 'titre', 'slogan', 'photo')
        }),
        ('Biographie', {
            'fields': ('biographie', 'vision')
        }),
        ('Contact & Réseaux', {
            'fields': ('email', 'telephone', 'facebook', 'twitter', 'instagram')
        }),
        ('Paramètres', {
            'fields': ('actif',)
        }),
    )


@admin.register(SecteurProgramme)
class SecteurProgrammeAdmin(admin.ModelAdmin):
    list_display = ('titre', 'icone', 'couleur', 'ordre', 'actif')
    list_editable = ('ordre', 'actif')
    inlines = [EngagementInline]


@admin.register(GaleriePhoto)
class GaleriePhotoAdmin(admin.ModelAdmin):
    list_display = ('titre', 'ordre')
    list_editable = ('ordre',)


@admin.register(MessageContact)
class MessageContactAdmin(admin.ModelAdmin):
    list_display = ('nom', 'email', 'sujet', 'date_envoi', 'lu')
    list_filter = ('lu',)
    list_editable = ('lu',)
    readonly_fields = ('nom', 'email', 'sujet', 'message', 'date_envoi')

    def has_add_permission(self, request):
        return False


# Personnalisation du panneau admin
admin.site.site_header = "🗳️ Administration Campagne"
admin.site.site_title = "Campagne Électorale"
admin.site.index_title = "Tableau de bord"
