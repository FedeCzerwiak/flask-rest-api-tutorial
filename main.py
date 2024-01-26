from flask import Flask
from flask_restful import Api, Resource

#We are gonna wrap our app in an API, using a RESTFUL API
app = Flask(__name__) 
api = Api(app) 

#This is a class that is a resource, that has methods to handle requests
class HelloWorld(Resource):
    def get(self):
        return {"Hello World"}


api.add_resource(HelloWorld, "/helloworld")

if __name__ == "__main__":
    #This starts the server, and gives us debuggin tools
    app.run(debug=True) 