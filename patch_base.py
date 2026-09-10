with open("library/templates/library/base.html", "r") as f:
    content = f.read()

# Add tour.css inside <head>
if "tour.css" not in content:
    content = content.replace(
        "</head>",
        '    <link rel="stylesheet" href="{% static \'css/tour.css\' %}">\n</head>'
    )

# Add globals and tour.js before </body>
tour_js = """
    <script>
        window.CSRF_TOKEN = "{{ csrf_token }}";
        window.TOUR_UPDATE_URL = "{% url 'users:update_tour_status' %}";
        window.COMPLETED_TOURS = {{ completed_tours|default:"[]"|safe }};
    </script>
    <script src="{% static 'js/tour.js' %}"></script>
"""
if "tour.js" not in content:
    content = content.replace(
        "</body>",
        f"{tour_js}\n</body>"
    )

with open("library/templates/library/base.html", "w") as f:
    f.write(content)
