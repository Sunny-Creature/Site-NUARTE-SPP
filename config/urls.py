"""
URL configuration for config project.
"""

from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include, reverse_lazy
from django.contrib.auth import views as auth_views
from usuarios.auth import LoginNUARTE

urlpatterns = [
    path("", include("nuarte.urls")),
    path("usuarios/", include("usuarios.urls")),
    path("dashboard/", include("dashboard.urls")),

    path("admin/", admin.site.urls),

    path("registro/",
        include((
            [
                path("login/",
                    LoginNUARTE.as_view(
                        template_name="registro/login.html",
                        redirect_authenticated_user=True
                    ),
                    name="login"
                ),

                path("logout/",
                    auth_views.LogoutView.as_view(),
                    name="logout"
                ),

                path("password_change/",
                    auth_views.PasswordChangeView.as_view(
                        template_name="registro/password_change_form.html",
                        success_url=reverse_lazy("registro:password_change_done")
                    ),
                    name="password_change"
                ),

                path("password_change/done/",
                    auth_views.PasswordChangeDoneView.as_view(
                        template_name="registro/password_change_done.html"
                    ),
                    name="password_change_done"
                ),
            ],
            "registro"
            ), namespace="registro")
        )
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)