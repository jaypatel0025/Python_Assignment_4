"""
Lab 20: Google Maps API
Display doctor locations using Google Maps API in Django.
"""

# templates/doctor/map.html
MAP_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Doctor Locations</title>
    <style>
        #map { height: 500px; width: 100%; }
    </style>
</head>
<body>
    <h2>Find Doctors Near You</h2>
    <div id="map"></div>

    <script>
        const doctors = [
            { name: 'Dr. Anjali Sharma', lat: 23.0225, lng: 72.5714, specialty: 'Cardiologist' },
            { name: 'Dr. Rahul Shah',    lat: 23.0335, lng: 72.5800, specialty: 'Orthopedic'   },
            { name: 'Dr. Priya Mehta',   lat: 23.0150, lng: 72.5650, specialty: 'Dermatologist' },
        ];

        function initMap() {
            const map = new google.maps.Map(document.getElementById('map'), {
                center: { lat: 23.0225, lng: 72.5714 },
                zoom: 13
            });

            doctors.forEach(doc => {
                const marker = new google.maps.Marker({
                    position: { lat: doc.lat, lng: doc.lng },
                    map: map,
                    title: doc.name
                });

                const infoWindow = new google.maps.InfoWindow({
                    content: `<b>${doc.name}</b><br>${doc.specialty}`
                });

                marker.addListener('click', () => infoWindow.open(map, marker));
            });
        }
    </script>
    <script async defer
        src="https://maps.googleapis.com/maps/api/js?key=YOUR_API_KEY&callback=initMap">
    </script>
</body>
</html>
"""

# doctor/views.py
from django.shortcuts import render

def doctor_map(request):
    return render(request, 'doctor/map.html')

# doctor/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('map/', views.doctor_map, name='doctor_map'),
]
