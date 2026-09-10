import json

with open("users/views.py", "r") as f:
    content = f.read()

new_view = """
import json
from .models import UserTour

@login_required
@require_POST
def update_tour_status(request):
    try:
        data = json.loads(request.body)
        tour_key = data.get('tour_key')
        version = data.get('version', 1)
        status = data.get('status')

        if not tour_key or status not in ['completed', 'dismissed']:
            return JsonResponse({'error': 'Invalid parameters'}, status=400)

        tour, created = UserTour.objects.update_or_create(
            user=request.user,
            tour_key=tour_key,
            defaults={'version': version, 'status': status}
        )
        return JsonResponse({'success': True, 'tour_key': tour.tour_key, 'status': tour.status})
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
"""

if "update_tour_status" not in content:
    with open("users/views.py", "a") as f:
        f.write("\n" + new_view)
