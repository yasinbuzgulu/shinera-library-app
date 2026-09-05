with open("library/templates/library/base.html", "r") as f:
    content = f.read()

# Load i18n at the top
if '{% load i18n %}' not in content:
    content = content.replace('<!DOCTYPE html>', '{% load i18n %}\n<!DOCTYPE html>')

# Replace My Library title with Shinera
content = content.replace('<title>{% block title %}My Library{% endblock %}</title>', '<title>{% block title %}Shinera{% endblock %}</title>')
content = content.replace('<h1 class="text-xl font-bold text-indigo-600">My Library</h1>', '<h1 class="text-xl font-bold text-indigo-600">Shinera</h1>')

# Add language switcher in the desktop header next to 'Add Book'
lang_switcher_desktop = """
        <div class="ml-auto mr-4 flex items-center">
            <form action="{% url 'set_language' %}" method="post" class="flex items-center space-x-2">
                {% csrf_token %}
                <input name="next" type="hidden" value="{{ request.path }}">
                <select name="language" onchange="this.form.submit()" class="bg-gray-100 border-none text-sm rounded-md focus:ring-indigo-500 cursor-pointer p-1">
                    {% get_current_language as LANGUAGE_CODE %}
                    {% get_available_languages as LANGUAGES %}
                    {% for lang in LANGUAGES %}
                        <option value="{{ lang.0 }}" {% if lang.0 == LANGUAGE_CODE %}selected{% endif %}>
                            {{ lang.0|upper }}
                        </option>
                    {% endfor %}
                </select>
            </form>
        </div>
"""
if 'set_language' not in content:
    content = content.replace('</header>', f"{lang_switcher_desktop}\n    </header>")

# Translate desktop navigation
content = content.replace('Home\n            </button>', '{% trans "Home" %}\n            </button>')
content = content.replace('Search\n            </button>', '{% trans "Search" %}\n            </button>')
content = content.replace('Profile\n            </button>', '{% trans "Profile" %}\n            </button>')
content = content.replace('Add Book\n            </button>', '{% trans "Add Book" %}\n            </button>')

# Translate mobile navigation
content = content.replace('<span class="text-xs font-medium">Home</span>', '<span class="text-xs font-medium">{% trans "Home" %}</span>')
content = content.replace('<span class="text-xs font-medium">Search</span>', '<span class="text-xs font-medium">{% trans "Search" %}</span>')
content = content.replace('<span class="text-xs font-medium mt-1">Add</span>', '<span class="text-xs font-medium mt-1">{% trans "Add" %}</span>')
content = content.replace('<span class="text-xs font-medium">Profile</span>', '<span class="text-xs font-medium">{% trans "Profile" %}</span>')

with open("library/templates/library/base.html", "w") as f:
    f.write(content)
