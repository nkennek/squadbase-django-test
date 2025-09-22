from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from datetime import datetime, timedelta
import random
import csv
import json


def dashboard(request):
    context = {
        "stats": get_stats(),
        "chart_data": get_chart_data(),
        "recent_activities": get_recent_activities(),
        "performance_data": get_performance_data(),
    }
    if request.headers.get("HX-Request"):
        return render(request, "dashboard/partials/overview_section.html", context)
    return render(request, "dashboard/dashboard_content.html", context)


def get_stats():
    return [
        {
            "label": "Total Users Hogehogehoge",
            "value": "12,543",
            "change": "+12.5%",
            "trend": "up",
        },
        {
            "label": "Monthly Revenue",
            "value": "$32,450",
            "change": "+8.2%",
            "trend": "up",
        },
        {
            "label": "Active Sessions",
            "value": "1,234",
            "change": "-2.1%",
            "trend": "down",
        },
        {
            "label": "Conversion Rate",
            "value": "3.45%",
            "change": "+0.5%",
            "trend": "up",
        },
    ]


def get_chart_data():
    labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    return {
        "labels": labels,
        "datasets": [
            {
                "label": "Revenue",
                "data": [25000, 28000, 26500, 31000, 29500, 32450],
                "borderColor": "rgb(0, 0, 0)",
                "backgroundColor": "rgba(0, 0, 0, 0.1)",
            },
            {
                "label": "Profit",
                "data": [8000, 9500, 9000, 11000, 10500, 12000],
                "borderColor": "rgb(102, 102, 102)",
                "backgroundColor": "rgba(102, 102, 102, 0.1)",
            },
        ],
    }


def get_recent_activities():
    activities = [
        {
            "user": "John Smith",
            "action": "New Order",
            "time": "5 mins ago",
            "status": "success",
        },
        {
            "user": "Sarah Johnson",
            "action": "Profile Updated",
            "time": "15 mins ago",
            "status": "info",
        },
        {
            "user": "Mike Wilson",
            "action": "Payment Completed",
            "time": "1 hour ago",
            "status": "success",
        },
        {
            "user": "Emma Davis",
            "action": "Login Failed",
            "time": "2 hours ago",
            "status": "error",
        },
        {
            "user": "James Brown",
            "action": "Review Posted",
            "time": "3 hours ago",
            "status": "info",
        },
    ]
    return activities


def get_performance_data():
    return [
        {"metric": "Page Load Speed", "value": "1.2s", "status": "good"},
        {"metric": "Server Response Time", "value": "245ms", "status": "good"},
        {"metric": "Error Rate", "value": "0.02%", "status": "excellent"},
        {"metric": "CPU Usage", "value": "68%", "status": "warning"},
        {"metric": "Memory Usage", "value": "45%", "status": "good"},
    ]


def update_chart(request):
    if request.headers.get("HX-Request"):
        period = request.GET.get("period", "6months")

        if period == "1month":
            labels = [f"Day {i}" for i in range(1, 31)]
            data1 = [random.randint(800, 1200) for _ in range(30)]
            data2 = [random.randint(300, 500) for _ in range(30)]
        elif period == "1year":
            labels = [
                "Jan",
                "Feb",
                "Mar",
                "Apr",
                "May",
                "Jun",
                "Jul",
                "Aug",
                "Sep",
                "Oct",
                "Nov",
                "Dec",
            ]
            data1 = [random.randint(20000, 35000) for _ in range(12)]
            data2 = [random.randint(7000, 13000) for _ in range(12)]
        else:
            labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
            data1 = [25000, 28000, 26500, 31000, 29500, 32450]
            data2 = [8000, 9500, 9000, 11000, 10500, 12000]

        chart_data = {
            "labels": labels,
            "datasets": [
                {
                    "label": "Revenue",
                    "data": data1,
                    "borderColor": "rgb(0, 0, 0)",
                    "backgroundColor": "rgba(0, 0, 0, 0.1)",
                },
                {
                    "label": "Profit",
                    "data": data2,
                    "borderColor": "rgb(102, 102, 102)",
                    "backgroundColor": "rgba(102, 102, 102, 0.1)",
                },
            ],
        }

        return render(
            request, "dashboard/partials/chart.html", {"chart_data": chart_data}
        )

    return JsonResponse({"error": "Invalid request"}, status=400)


def update_activities(request):
    if request.headers.get("HX-Request"):
        activities = get_recent_activities()
        new_activity = {
            "user": f"User{random.randint(1, 100)}",
            "action": random.choice(
                ["New Order", "Login", "Payment Completed", "Profile Updated"]
            ),
            "time": "Just now",
            "status": random.choice(["success", "info", "error"]),
        }
        activities.insert(0, new_activity)
        activities = activities[:5]

        return render(
            request,
            "dashboard/partials/activities.html",
            {"recent_activities": activities},
        )

    return JsonResponse({"error": "Invalid request"}, status=400)


def orders(request):
    status_filter = request.GET.get("status", "all")
    date_filter = request.GET.get("date", "all")

    orders_list = get_orders_list(status_filter, date_filter)

    context = {
        "orders_list": orders_list,
        "order_stats": get_order_stats(),
        "current_status_filter": status_filter,
        "current_date_filter": date_filter,
        "status_options": ["all", "Pending", "Processing", "Shipped", "Delivered"],
        "date_options": [
            ("all", "All Time"),
            ("today", "Today"),
            ("week", "This Week"),
            ("month", "This Month"),
        ],
    }
    if request.headers.get("HX-Request"):
        return render(request, "dashboard/partials/orders_section.html", context)
    return render(request, "dashboard/orders.html", context)


def get_orders_list(status_filter="all", date_filter="all"):
    all_orders = [
        {
            "id": "#ORD-001",
            "customer": "John Doe",
            "date": "2024-01-15",
            "amount": "$450",
            "status": "Delivered",
        },
        {
            "id": "#ORD-002",
            "customer": "Jane Smith",
            "date": "2024-01-16",
            "amount": "$230",
            "status": "Processing",
        },
        {
            "id": "#ORD-003",
            "customer": "Bob Johnson",
            "date": "2024-01-17",
            "amount": "$680",
            "status": "Shipped",
        },
        {
            "id": "#ORD-004",
            "customer": "Alice Brown",
            "date": "2024-01-18",
            "amount": "$120",
            "status": "Pending",
        },
        {
            "id": "#ORD-005",
            "customer": "Charlie Wilson",
            "date": "2024-01-19",
            "amount": "$890",
            "status": "Delivered",
        },
        {
            "id": "#ORD-006",
            "customer": "Sarah Davis",
            "date": "2024-01-20",
            "amount": "$340",
            "status": "Processing",
        },
        {
            "id": "#ORD-007",
            "customer": "Mike Miller",
            "date": "2024-01-21",
            "amount": "$520",
            "status": "Pending",
        },
        {
            "id": "#ORD-008",
            "customer": "Lisa Garcia",
            "date": "2024-01-22",
            "amount": "$780",
            "status": "Shipped",
        },
        {
            "id": "#ORD-009",
            "customer": "Tom Anderson",
            "date": "2024-01-23",
            "amount": "$290",
            "status": "Delivered",
        },
        {
            "id": "#ORD-010",
            "customer": "Amy White",
            "date": "2024-01-24",
            "amount": "$650",
            "status": "Processing",
        },
    ]

    filtered_orders = all_orders

    # Status filter
    if status_filter != "all":
        filtered_orders = [
            order for order in filtered_orders if order["status"] == status_filter
        ]

    # Date filter (simplified for demo)
    if date_filter == "today":
        filtered_orders = [
            order for order in filtered_orders if order["date"] == "2024-01-24"
        ]
    elif date_filter == "week":
        # Last 7 orders for demo
        filtered_orders = filtered_orders[-7:]
    elif date_filter == "month":
        # All orders are from this month in demo
        pass

    return filtered_orders


def get_order_stats():
    return {"total_orders": 1234, "pending": 45, "processing": 89, "delivered": 1100}


def export_orders(request):
    status_filter = request.GET.get("status", "all")
    date_filter = request.GET.get("date", "all")
    format_type = request.GET.get("format", "csv")

    orders = get_orders_list(status_filter, date_filter)

    if format_type == "csv":
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = 'attachment; filename="orders_export.csv"'

        writer = csv.writer(response)
        writer.writerow(["Order ID", "Customer", "Date", "Amount", "Status"])

        for order in orders:
            writer.writerow(
                [
                    order["id"],
                    order["customer"],
                    order["date"],
                    order["amount"],
                    order["status"],
                ]
            )

        return response

    elif format_type == "json":
        response = HttpResponse(
            json.dumps(orders, indent=2), content_type="application/json"
        )
        response["Content-Disposition"] = 'attachment; filename="orders_export.json"'
        return response

    return JsonResponse({"error": "Invalid format"}, status=400)


def filter_orders(request):
    if request.headers.get("HX-Request"):
        status_filter = request.GET.get("status", "all")
        date_filter = request.GET.get("date", "all")

        orders_list = get_orders_list(status_filter, date_filter)

        context = {
            "orders_list": orders_list,
            "order_stats": get_order_stats(),
            "current_status_filter": status_filter,
            "current_date_filter": date_filter,
            "status_options": ["all", "Pending", "Processing", "Shipped", "Delivered"],
            "date_options": [
                ("all", "All Time"),
                ("today", "Today"),
                ("week", "This Week"),
                ("month", "This Month"),
            ],
        }

        return render(request, "dashboard/partials/orders_table.html", context)

    return JsonResponse({"error": "Invalid request"}, status=400)
