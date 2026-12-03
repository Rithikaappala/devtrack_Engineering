import json

from django.conf import settings
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CriticalIssue, Issue, LowPriorityIssue, Reporter


# ---------------------------------------------------------
# Common JSON file functions
# ---------------------------------------------------------

def read_json_file(file_name):

    file_path = settings.BASE_DIR / file_name

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        if content.strip():
            data = json.loads(content)

            # Handle a file containing JSON null
            if data is None:
                return []

            return data

        return []

    except FileNotFoundError:
        # Create the file if it does not exist
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump([], file, indent=2)

        return []

    except json.JSONDecodeError:
        return []


def write_json_file(file_name, content):

    file_path = settings.BASE_DIR / file_name

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(content, file, indent=2)


# ---------------------------------------------------------
# Issues API
# ---------------------------------------------------------

class IssuesView(APIView):

    def get(self, request):
        issue_id = request.GET.get("id")
        issue_status = request.GET.get("status")

        content = read_json_file("issues.json")

        # Get a specific issue by ID
        if issue_id is not None:

            for issue in content:
                if str(issue["id"]) == str(issue_id):
                    return JsonResponse(issue, status=200)

            return JsonResponse(
                {"error": "Issue not found"},
                status=404
            )

        # Filter issues by status
        if issue_status is not None:
            issues = [
                issue
                for issue in content
                if issue.get("status") == issue_status
            ]
        else:
            issues = content

        return Response(issues, status=200)

    def post(self, request):
        data = request.data
        priority = data.get("priority")

        # Create the appropriate issue object
        if priority == "critical":
            issue = CriticalIssue(**data)

        elif priority == "low":
            issue = LowPriorityIssue(**data)

        else:
            issue = Issue(**data)

        # Validate issue data
        try:
            issue.validate()

        except Exception as error:
            return JsonResponse(
                {"message": str(error)},
                status=400
            )

        # Read reporters from reporter.json
        reporter_data = read_json_file("reporter.json")

        # Check whether the given reporter ID exists
        reporter_exists = False

        for reporter in reporter_data:
            if str(reporter.get("id")) == str(issue.reporter_id):
                reporter_exists = True
                break

        if not reporter_exists:
            return JsonResponse(
                {"message": "Given Reporter ID is not available"},
                status=400
            )

        # Read existing issues
        content = read_json_file("issues.json")

        # Convert issue object into a dictionary
        issue_data = issue.to_dict()

        # Add the new issue
        content.append(issue_data)

        # Save all issues
        write_json_file("issues.json", content)

        # Prepare the response
        response_data = issue.to_dict()
        response_data["message"] = issue.describe()

        return JsonResponse(
            response_data,
            status=201
        )


# ---------------------------------------------------------
# Reporter API
# ---------------------------------------------------------

class ReporterView(APIView):

    def get(self, request):
        reporter_id = request.GET.get("id")

        content = read_json_file("reporter.json")

        # Get a specific reporter by ID
        if reporter_id is not None:

            for reporter in content:
                if str(reporter["id"]) == str(reporter_id):
                    return JsonResponse(
                        reporter,
                        status=200
                    )

            return JsonResponse(
                {"message": "Reporter ID is not found"},
                status=404
            )

        # Return all reporters
        return JsonResponse(
            content,
            safe=False,
            status=200
        )

    def post(self, request):
        data = request.data

        # Create Reporter object
        reporter = Reporter(**data)

        # Validate reporter data
        try:
            reporter.validate()

        except Exception as error:
            return JsonResponse(
                {"message": str(error)},
                status=400
            )

        # Read existing reporters
        content = read_json_file("reporter.json")

        # Convert Reporter object into a dictionary
        reporter_data = reporter.to_dict()

        # Add the new reporter
        content.append(reporter_data)

        # Save all reporters
        write_json_file("reporter.json", content)

        return JsonResponse(
            reporter_data,
            status=201
        )