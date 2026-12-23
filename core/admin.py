from django.contrib import admin
from django.utils.html import format_html
from .models import Profile, Post, LikePost, FollowersCount


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "id_user", "location", "avatar_preview")
    search_fields = ("user__username", "location", "bio")
    list_filter = ("location",)

    @admin.display(description="Profile Image")
    def avatar_preview(self, obj):
        if obj.profileimg:
            return format_html('<img src="{}" style="width:36px;height:36px;border-radius:50%;object-fit:cover;" />', obj.profileimg.url)
        return "-"


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("user", "caption_short", "no_of_likes", "created_at", "image_preview")
    search_fields = ("user", "caption")
    list_filter = ("created_at",)
    ordering = ("-created_at",)

    @admin.display(description="Caption")
    def caption_short(self, obj):
        return (obj.caption[:50] + "...") if len(obj.caption) > 50 else obj.caption

    @admin.display(description="Image")
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:48px;height:36px;object-fit:cover;border-radius:4px;" />', obj.image.url)
        return "-"


@admin.register(LikePost)
class LikePostAdmin(admin.ModelAdmin):
    list_display = ("username", "post_id")
    search_fields = ("username", "post_id")


@admin.register(FollowersCount)
class FollowersCountAdmin(admin.ModelAdmin):
    list_display = ("follower", "user")
    search_fields = ("follower", "user")
