from django.http import JsonResponse
from .models import Agency, Snapshot
from django.shortcuts import render
from django.core.serializers.json import DjangoJSONEncoder

def word_count(request):
    data = {}
    for agency in Agency.objects.all():
        latest = Snapshot.objects.filter(agency=agency).order_by("-captured_at").first()
        if latest:
            data[agency.name] = latest.word_count
    return JsonResponse(data)

def checksum(request):
    data = {}
    for agency in Agency.objects.all():
        latest = Snapshot.objects.filter(agency=agency).order_by("-captured_at").first()
        if latest:
            data[agency.name] = latest.checksum
    return JsonResponse(data)

def custom_metric(request):
    data = {}
    for agency in Agency.objects.all():
        latest = Snapshot.objects.filter(agency=agency).order_by("-captured_at").first()
        if latest:
            data[agency.name] = latest.density_score
    return JsonResponse(data)

def dashboard_view(request):
    latest_snapshots = Snapshot.objects.order_by('-captured_at')[:20]
    agencies = [
        {
            "name": snap.agency.name,  # .name to fix display
            "word_count": snap.word_count,
            "checksum": snap.checksum,
            "density": snap.density_score,
        }
        for snap in latest_snapshots
    ]
    return render(request, "dashboard.html", {"agencies": agencies})

def dashboard_data_api(request):
    latest_snapshots = Snapshot.objects.order_by('-captured_at')[:20]
    data = [
        {
            "agency": snap.agency.name,
            "word_count": snap.word_count,
            "checksum": snap.checksum,
            "density": snap.density_score,
            "captured_at": snap.captured_at,
        }
        for snap in latest_snapshots
    ]
    return JsonResponse({"agencies": data})

def snapshot_history(request):
    data = {}

    for agency in Agency.objects.all():
        snapshots = Snapshot.objects.filter(agency=agency).order_by("captured_at")
        data[agency.name] = [
            {
                "date": snap.captured_at.strftime("%Y-%m-%d %H:%M"),
                "word_count": snap.word_count,
                "density": snap.density_score
            }
            for snap in snapshots
        ]

    return JsonResponse(data, encoder=DjangoJSONEncoder)