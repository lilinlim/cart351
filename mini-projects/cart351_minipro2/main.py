from flask import Flask,render_template,request,redirect,url_for, jsonify
import os #os means operating system, related to filepaths, etc
from uploader import convert_image_to_ascii
from uploader2 import convert_gif_to_ascii
#NOTE no need for PIL because its in the ASCII files
#for mongoDB
from flask_pymongo import PyMongo
from dotenv import load_dotenv

app = Flask(__name__)

#configuration of file uploads
UPLOAD_FOLDER = 'static/uploads' 
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 # 16 MB limit

load_dotenv()  # Load variables from .env and .flaskenv
db_user = os.getenv('MONGODB_USERNAME')
db_pass = os.getenv('MONGODB_PASSWORD')
print(db_user)
db_name = os.getenv('DATABASE_NAME') 

uri = os.getenv("MONGODB_URI")
uri = uri+f"/{db_name}?retryWrites=true&w=majority"

# set a config var
app.config["MONGO_URI"] = uri
app.secret_key = 'BAD_SECRET_KEY'
mongo = PyMongo(app)

try:
    #get details of the client
    print (mongo.cx)
    #get db
    print (mongo.db)
    #get collection
    print (mongo.db.miniproj)
    print("You successfully connected to MongoDB!")
except Exception as e:
    print(e)

#default route
@app.route('/')
def index():
   return render_template("index.html")

@app.route('/uploading')
def uploadImage():
    return render_template("upload.html")

#showing convertion
@app.route("/conversionComplete", methods=["POST"])
def conversionComplete():

    uploadedfile = request.files["the_file"]

    #sets the current filepath to the upload folder
    filePath = os.path.join(app.config["UPLOAD_FOLDER"], uploadedfile.filename)
    app.logger.info(filePath)

    #
    uploadedfile.save(filePath)
    app.logger.info(uploadedfile.filename)
    
    ascii_art = convert_image_to_ascii(filePath, 80)

    #returns BOTH the image uploaded and the ascii art
    return jsonify({"imagePath": filePath, "asciiArt": ascii_art})

#route to upload image
@app.route('/uploading2')
def uploadGif():
    return render_template("upload2.html")

#showing convertion
@app.route("/conversion2Complete", methods=["POST"])
def conversion2Complete():

    uploadedfile = request.files["the_file"]

    #sets the current filepath to the upload folder
    filePath = os.path.join(app.config["UPLOAD_FOLDER"], uploadedfile.filename)
    app.logger.info(filePath)

    uploadedfile.save(filePath)
    app.logger.info(uploadedfile.filename)

    #colour variables
    #default is pink and black
    bg_clr = request.form.get("bg_clr", "pink")
    font_clr = request.form.get("font_clr", "black")

    #calling 
    ascii_frames = convert_gif_to_ascii(filePath, 80, bg_clr, font_clr)

    dataToMongo = {
        'imagePath': f"uploads/{uploadedfile.filename}"
        }

    #return output with paths
    return jsonify({"imagePath": filePath, "asciiFrames": ascii_frames})

    #commented out because not fully working
    #still saves the uploaded gif and modified gif in folder, but doesn't show on page + not on mongodb
    # try:
    #     res = mongo.db.miniproj.insert_one(dataToMongo)
    #     #returns the image and frames
    #     return jsonify({"imagePath": filePath, "asciiFrames": ascii_frames})
    
    # except Exception as e:
    #     print(e)

#always at the end
app.run(debug=True)