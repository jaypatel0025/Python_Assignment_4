"""
Practical 20: Google Maps API - Display Doctor Locations
"""

# ---- doctor/views.py ----
from django.shortcuts import render

DOCTORS_DATA = [
    {'name': 'Dr. Anjali Sharma',  'specialty': 'Cardiologist',  'lat': 23.0225, 'lng': 72.5714, 'address': 'Navrangpura, Ahmedabad'},
    {'name': 'Dr. Rahul Shah',     'specialty': 'Orthopedic',    'lat': 23.0335, 'lng': 72.5800, 'address': 'Satellite, Ahmedabad'},
    {'name': 'Dr. Priya Mehta',    'specialty': 'Dermatologist', 'lat': 23.0150, 'lng': 72.5650, 'address': 'Paldi, Ahmedabad'},
    {'name': 'Dr. Sameer Patel',   'specialty': 'Neurologist',   'lat': 23.0450, 'lng': 72.5530, 'address': 'Bopal, Ahmedabad'},
    {'name': 'Dr. Kavita Joshi',   'specialty': 'Pediatrician',  'lat': 23.0100, 'lng': 72.5900, 'address': 'Maninagar, Ahmedabad'},
]

def doctor_map(request):
    import json
    return render(request, 'doctor/map.html', {
        'doctors_json': json.dumps(DOCTORS_DATA)
    })

# ---- templates/doctor/map.html ----
MAP_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Doctor Locations - Doctor Finder</title>
    <style>
        * { margin:0; padding:0; box-sizing:border-box; }
        body { font-family: 'Segoe UI', sans-serif; }
        #header {
            background: #1a237e; color: white;
            padding: 16px 24px; display: flex;
            align-items: center; gap: 12px;
        }
        #map { height: calc(100vh - 60px); width: 100%; }
        .info-window { min-width: 180px; }
        .info-window h3 { color: #1a237e; margin-bottom: 4px; }
        .info-window p  { color: #555; font-size: 13px; margin: 2px 0; }
    </style>
</head>
<body>
    <div id="header">
        <span style="font-size:24px;">🗺️</span>
        <div>
            <h2>Doctor Finder - Map View</h2>
            <p style="font-size:13px;opacity:0.8;">Click a marker to see doctor details</p>
        </div>
    </div>
    <div id="map"></div>

    <script>
        const doctorsData = {{ doctors_json|safe }};

        function initMap() {
            const center = { lat: 23.0225, lng: 72.5714 };
            const map = new google.maps.Map(document.getElementById('map'), {
                center: center,
                zoom: 13,
                styles: [
                    { featureType: 'poi.business', stylers: [{ visibility: 'off' }] }
                ]
            });

            const icons = {
                'Cardiologist':  '❤️', 'Orthopedic': '🦴', 'Dermatologist': '🧴',
                'Neurologist':   '🧠', 'Pediatrician': '👶'
            };

            doctorsData.forEach(doc => {
                const marker = new google.maps.Marker({
                    position: { lat: doc.lat, lng: doc.lng },
                    map: map,
                    title: doc.name,
                    animation: google.maps.Animation.DROP
                });

                const infoContent = `
                    <div class="info-window">
                        <h3>${icons[doc.specialty] || '👨‍⚕️'} ${doc.name}</h3>
                        <p><strong>Specialty:</strong> ${doc.specialty}</p>
                        <p><strong>Address:</strong> ${doc.address}</p>
                        <a href="/doctors/profile/?name=${encodeURIComponent(doc.name)}"
                           style="color:#1a237e;">Book Appointment →</a>
                    </div>`;

                const infoWindow = new google.maps.InfoWindow({ content: infoContent });
                marker.addListener('click', () => {
                    infoWindow.open(map, marker);
                });
            });
        }
    </script>
    <script async defer
        src="https://maps.googleapis.com/maps/api/js?key=YOUR_GOOGLE_MAPS_API_KEY&callback=initMap">
    </script>
</body>
</html>
"""

# ---- doctor/urls.py ----
URL_EXAMPLE = """
from django.urls import path
from . import views
urlpatterns = [
    path('map/', views.doctor_map, name='doctor_map'),
]
"""

# To get API key:
# 1. Visit: https://console.cloud.google.com
# 2. Create project → Enable 'Maps JavaScript API'
# 3. Credentials → Create API Key
# 4. Replace YOUR_GOOGLE_MAPS_API_KEY in the template
