from django.shortcuts import render

def feedback_list(request):
    feedbacks = [
        {'title': 'Service Feedback 1', 'description': 'Very helpful staff', 'category': 'Praise', 'created_at': '2026-04-01 10:00'},
        {'title': 'Service Feedback 2', 'description': 'Delayed response', 'category': 'Complaint', 'created_at': '2026-04-01 12:30'},
    ]
    return render(request, 'feedback/feedback_list.html', {'feedbacks': feedbacks})

def feedback(request):
    return render(request, 'feedback/feedback.html')