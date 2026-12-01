from django.shortcuts import render, get_object_or_404
from .forms import CommentForm
from blog.models import Post
from django.views import View
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.views.generic import TemplateView
from django.views.generic.list import ListView

# Create your views here.

class MainPageView(TemplateView):
    template_name = "blog/main_page.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        latest_posts = Post.objects.all().order_by("-date")[:3]
        context["posts"] = latest_posts
        return context


class AllPostsView(ListView):
    template_name = "blog/all_posts.html"
    model = Post
    context_object_name = "posts"


class PostDetailView(View):
    def render_post(self, request, post, comment_form):
        read_later_ids = request.session.get("read_later_ids", [])
        return render(request, "blog/post_detail.html", {
            "post": post,
            "post_tags": post.tags.all(),
            "is_read_later": post.id in read_later_ids,
            "comment_form": comment_form,
            "comments": post.comments.all().order_by("-id"),
        })

    def get(self, request, slug):
        post = get_object_or_404(Post, slug=slug)
        return self.render_post(request, post, CommentForm())

    def post(self, request, slug):
        post = get_object_or_404(Post, slug=slug)
        comment_form = CommentForm(request.POST)

        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.save()
            return HttpResponseRedirect(request.path)

        return self.render_post(request, post, comment_form)


class ReadLaterView(View):
    def get(self, request):
        ids = request.session.get("read_later_ids", [])
        posts_list = Post.objects.filter(pk__in=ids)
        return render(request, "blog/read_later.html", {
            "posts": posts_list
        })

    def post(self, request):
        post = get_object_or_404(Post, pk=request.POST["read_later"])
        ids = request.session.get("read_later_ids", [])

        if post.id in ids:
            ids.remove(post.id)
        else:
            ids.append(post.id)

        request.session["read_later_ids"] = ids
        return HttpResponseRedirect(reverse("post_details", args=[post.slug]))

