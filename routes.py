from flask import Blueprint, render_template, request
from services.crop_service import recommend_crop

web_bp = Blueprint("web", __name__)

@web_bp.route("/")
def home():
    return render_template("home.html")


@web_bp.route("/crop_form")
def crop_form():
    return render_template("crop_form.html")

@web_bp.route("/crop", methods=["POST"])
def crop_predict():
    N = float(request.form.get("N"))
    P = float(request.form.get("P"))
    K = float(request.form.get("K"))
    temperature = float(request.form.get("temperature"))
    humidity = float(request.form.get("humidity"))
    ph = float(request.form.get("ph"))
    rainfall = float(request.form.get("rainfall"))

    result = recommend_crop(N, P, K, temperature, humidity, ph, rainfall)

    return f"<h2>Recommended Crop: {result}</h2><br><a href='/web/crop_form'>Back</a>"


from services.fertilizer_service import recommend_fertilizer

@web_bp.route("/fertilizer_form")
def fertilizer_form():
    return render_template("fertilizer_form.html")

@web_bp.route("/fertilizer", methods=["POST"])
def fertilizer_predict():
    N = float(request.form.get("N"))
    P = float(request.form.get("P"))
    K = float(request.form.get("K"))

    result = recommend_fertilizer(N, P, K)

    return f"<h2>Recommended Fertilizer: {result}</h2><br><a href='/web/fertilizer_form'>Back</a>"


from services.weather_service import get_weather, crop_alert

# Weather form page
@web_bp.route("/weather_form")
def weather_form():
    return render_template("weather_form.html")

# Handle form submission
@web_bp.route("/weather", methods=["POST"])
def weather_result():
    city = request.form.get("city")
    weather_data = get_weather(city)
    alerts = crop_alert(weather_data)

    return render_template("weather_result.html", city=city, weather=weather_data, alerts=alerts)


@web_bp.route("/flowise")
def flowise_chat():
    return render_template("flowise_chat.html")

