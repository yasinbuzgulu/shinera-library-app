with open("library/templates/library/base.html", "r") as f:
    content = f.read()

header_replacement = """    <!-- Top Header -->
    <header class="bg-white shadow-sm sticky top-0 z-10 p-4 flex items-center justify-between">
        <h1 class="text-xl font-bold text-indigo-600">My Library</h1>
        
        <!-- Desktop Navigation -->
        <div class="hidden md:flex items-center space-x-6">
            <button hx-get="{% url 'library:book_list' %}" hx-target="#main-content" hx-push-url="true" class="text-gray-600 hover:text-indigo-600 font-medium flex items-center">
                <svg class="w-5 h-5 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"></path></svg>
                Home
            </button>
            <button hx-get="{% url 'library:search' %}" hx-target="#main-content" hx-push-url="true" class="text-gray-600 hover:text-indigo-600 font-medium flex items-center">
                <svg class="w-5 h-5 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path></svg>
                Search
            </button>
            <button hx-get="{% url 'library:profile' %}" hx-target="#main-content" hx-push-url="true" class="text-gray-600 hover:text-indigo-600 font-medium flex items-center">
                <svg class="w-5 h-5 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path></svg>
                Profile
            </button>
            <button hx-get="{% url 'library:add_book' %}" hx-target="#modal-container" class="bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700 font-medium flex items-center shadow-sm">
                <svg class="w-5 h-5 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path></svg>
                Add Book
            </button>
        </div>

        <div class="htmx-indicator md:ml-4">
            <svg class="animate-spin h-5 w-5 text-indigo-600" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
        </div>
    </header>"""

import re
content = re.sub(r'<!-- Top Header \(Mobile\) -->.*?</header>', header_replacement, content, flags=re.DOTALL)

with open("library/templates/library/base.html", "w") as f:
    f.write(content)

