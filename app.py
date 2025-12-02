from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Temperature Converter API"})


@app.route("/convert", methods=["GET"])
def convert_temp():
    try:
        celsius = float(request.args.get("celsius"))
        fahrenheit = (celsius * 9/5) + 32
        return jsonify({
            "celsius": celsius,
            "fahrenheit": fahrenheit
        })
    except:
        return jsonify({"error": "Please provide ?celsius=value"}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
