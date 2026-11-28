"""URLs."""

from rest_framework.routers import SimpleRouter

from .views import GenerateRosterViewSet, TimeSlotViewSet

router = SimpleRouter()
router.register("timeslots", TimeSlotViewSet, basename="timeslots")
router.register("generate", GenerateRosterViewSet, basename="generate")
urlpatterns = router.urls
