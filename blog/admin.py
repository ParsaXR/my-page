from django.contrib import admin
from blog.models import Post,Author,Tag,Comment

# Register your models here.

class PostAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_display = ("title", "author", "date",)
    list_filter = ("date",)

class CommentAdmin(admin.ModelAdmin):
    list_display = ("user_name", "post",)
    list_filter = ("post",)

admin.site.register(Post,PostAdmin)
admin.site.register(Author)
admin.site.register(Tag)
admin.site.register(Comment, CommentAdmin)