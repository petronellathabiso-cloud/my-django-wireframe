from django.shortcuts import render

# Homepage
def home(request):
    return render(request, 'reports/home.html')

# Reports page
def report_list(request):
    reports = [
        {'title': 'Pothole on Main Street', 'description': 'Large pothole near the intersection', 'category': 'Pothole', 'created_at': '2026-04-02 15:00'},
        {'title': 'Water Leak in Park', 'description': 'Broken pipe causing water leakage', 'category': 'Water Leak', 'created_at': '2026-04-02 14:30'},
    ]
    return render(request, 'report/report_list.html', {'reports': reports})

def submit_report(request):
    return render(request, 'reports/submit_report.html')  # t