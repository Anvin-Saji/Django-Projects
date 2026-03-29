import datetime

class SimpleMiddleware:

    def _init_(self,get_response):
        self.get_response=get_response
        print("Middleware initialized")
    def _call_(self,request):
        print(f"Request received at {datetime.datetime.now()}->{request.method}")
        print("Before view execution")
        response=self.get_response(request)
        print("After view execution")
        print(f"Response status - {response.status_code}")
        return response