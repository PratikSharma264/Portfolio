from django.conf import settings
from django.core.mail import EmailMessage
from django.http import HttpResponse
from django.http import Http404
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_GET, require_POST
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .data import BLOG_POSTS, EDUCATION, PROFILE, PROJECTS, RESEARCH, SKILLS
from .serializers import ContactSerializer, NewsletterSerializer

NAV = [("#about", "About"), ("#skills", "Skills"), ("#projects", "Projects"), ("#research", "Research"), ("#education", "Education"), ("/blog/", "Blog"), ("#contact", "Contact")]

def shared(request):
    nav_links = [
        (f"/{href}" if href.startswith("#") and request.path != "/" else href, label)
        for href, label in NAV
    ]
    return {"profile": PROFILE, "nav_links": nav_links, "year": timezone.now().year}

@require_GET
def home(request):
    projects = PROJECTS
    category = request.GET.get("category", "all")
    if category in ("ai", "web"):
        projects = [p for p in projects if p["category"] == category]
    return render(request, "portfolio/home.html", {**shared(request), "skills": SKILLS, "projects": projects, "active_category": category, "research": RESEARCH, "education": EDUCATION, "blog_posts": BLOG_POSTS})

@require_GET
def blog(request):
    query = request.GET.get("q", "").strip().lower()
    category = request.GET.get("category", "")
    tag = request.GET.get("tag", "")
    posts = [p for p in BLOG_POSTS if (not query or query in (p["title"] + " " + p["excerpt"]).lower()) and (not category or category == p["category"]) and (not tag or tag in p["tags"])]
    categories = sorted({p["category"] for p in BLOG_POSTS})
    tags = sorted({t for p in BLOG_POSTS for t in p["tags"]})
    return render(request, "portfolio/blog.html", {**shared(request), "posts": posts, "categories": categories, "tags": tags, "query": request.GET.get("q", ""), "active_category": category, "active_tag": tag})

@require_GET
def blog_detail(request, slug):
    post = next((item for item in BLOG_POSTS if item["slug"] == slug), None)
    if not post:
        raise Http404("Blog post not found")
    return render(request, "portfolio/blog_detail.html", {**shared(request), "post": post})

@api_view(["GET"])
def portfolio_api(request):
    return Response({"profile": PROFILE, "skills": SKILLS, "projects": PROJECTS, "research": RESEARCH, "education": EDUCATION, "blog_posts": BLOG_POSTS})

@api_view(["GET"])
def projects_api(request):
    projects = PROJECTS
    category = request.query_params.get("category")
    if category in ("ai", "web"):
        projects = [p for p in projects if p["category"] == category]
    return Response(projects)

@api_view(["GET"])
def project_api(request, slug):
    project = next((item for item in PROJECTS if item["slug"] == slug), None)
    if not project:
        return Response({"detail": "Not found."}, status=404)
    return Response(project)

@api_view(["POST"])
def contact_api(request):
    serializer = ContactSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({"ok": False, "error": serializer.errors}, status=400)
    if not settings.EMAIL_HOST or not settings.EMAIL_HOST_USER or not settings.EMAIL_HOST_PASSWORD:
        return Response({"ok": False, "error": "Email service is not configured yet."}, status=503)
    data = serializer.validated_data
    try:
        message = EmailMessage(
            subject=f"[Portfolio] {data['subject']}",
            body=f"Name: {data['name']}\nEmail: {data['email']}\n\n{data['message']}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[settings.CONTACT_TO_EMAIL],
            reply_to=[data["email"]],
        )
        message.send(fail_silently=False)
    except Exception:
        return Response({"ok": False, "error": "Failed to send email."}, status=500)
    return Response({"ok": True})

@api_view(["POST"])
def newsletter_api(request):
    serializer = NewsletterSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({"ok": False, "error": serializer.errors}, status=400)
    return Response({"ok": True, "message": "Thanks for subscribing. Newsletter delivery is not connected yet."}, status=202)

@require_GET
def robots(request):
    return HttpResponse(f"User-agent: *\nAllow: /\nSitemap: {PROFILE['site_url']}sitemap.xml\n", content_type="text/plain")

@require_GET
def sitemap(request):
    urls = [PROFILE["site_url"], PROFILE["site_url"] + "blog/"] + [PROFILE["site_url"] + "blog/" + post["slug"] + "/" for post in BLOG_POSTS]
    body = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{url}</loc></url>" for url in urls) + "</urlset>"
    return HttpResponse(body, content_type="application/xml")
