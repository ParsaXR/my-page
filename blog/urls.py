from django.urls import path
from . import views

urlpatterns = [
    path("", views.MainPageView.as_view(), name="blog_page"),
    path("all-posts", views.AllPostsView.as_view(), name="all_posts"),
    path("all-posts/read_later", views.ReadLaterView.as_view(), name="read_later"),
    path("all-posts/<slug:slug>", views.PostDetailView.as_view(), name="post_details"),
]