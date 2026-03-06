from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import GroupInviteViewSet, GroupViewSet, MembershipViewSet

router = DefaultRouter()
router.register("chamas", GroupViewSet, basename="chama")
router.register("memberships", MembershipViewSet, basename="membership")
router.register("invites", GroupInviteViewSet, basename="group-invite")

urlpatterns = [path("", include(router.urls))]
