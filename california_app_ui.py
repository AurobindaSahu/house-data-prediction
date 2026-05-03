import joblib
import numpy as np
import sklearn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI()

loaded_model = joblib.load("california1.joblib")
Model = loaded_model["model"]
cols = loaded_model["columns"]

# ================= HOME PAGE =================
@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<title>AI House Price Predictor</title>
<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family: 'Segoe UI', sans-serif;
}

body{
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    overflow:hidden;
}

/* 🌌 AI Background */
body::before{
    content:"";
    position:fixed;
    width:100%;
    height:100%;
    background:url('https://images.unsplash.com/photo-1506744038136-46273834b3fb') no-repeat center center/cover;
    filter:blur(10px) brightness(0.5);
    z-index:-1;
}

/* 💎 Liquid Glass Container */
.container{
    width:480px;
    padding:40px;
    background:rgba(255,255,255,0.1);
    backdrop-filter:blur(25px);
    border-radius:20px;
    border:1px solid rgba(255,255,255,0.2);
    box-shadow:0 0 40px rgba(0,255,255,0.4);
    text-align:center;
    color:white;
    animation:float 4s ease-in-out infinite;
}

@keyframes float{
    0%{transform:translateY(0px);}
    50%{transform:translateY(-10px);}
    100%{transform:translateY(0px);}
}

h1{
    margin-bottom:25px;
    color:cyan;
}

.grid{
    display:grid;
    grid-template-columns:1fr 1fr;
    gap:15px;
    margin-bottom:20px;
}

input{
    padding:10px;
    border:none;
    border-radius:10px;
    outline:none;
    background:rgba(255,255,255,0.2);
    color:white;
    text-align:center;
}

input::placeholder{
    color:#ddd;
}

button{
    padding:12px 30px;
    border:none;
    border-radius:30px;
    background:linear-gradient(45deg,cyan,blue);
    color:white;
    font-size:16px;
    cursor:pointer;
    transition:0.4s;
}

button:hover{
    transform:scale(1.1);
    box-shadow:0 0 20px cyan;
}

#result{
    margin-top:20px;
    font-size:20px;
}

</style>
</head>
<body>

<div class="container">
    <h1>🏠 AI California Price Predictor</h1>

    <div class="grid">
        <input type="number" step="any" id="MedInc" placeholder="Median Income">
        <input type="number" step="any" id="HouseAge" placeholder="House Age">
        <input type="number" step="any" id="AveRooms" placeholder="Average Rooms">
        <input type="number" step="any" id="Population" placeholder="Population">
        <input type="number" step="any" id="AveOccup" placeholder="Average Occupancy">
        <input type="number" step="any" id="Latitude" placeholder="Latitude">
    </div>

    <button onclick="predict()">Predict Price</button>

    <div id="result"></div>
</div>

<script>
async function predict(){

    let MedInc = document.getElementById("MedInc").value;
    let HouseAge = document.getElementById("HouseAge").value;
    let AveRooms = document.getElementById("AveRooms").value;
    let Population = document.getElementById("Population").value;
    let AveOccup = document.getElementById("AveOccup").value;
    let Latitude = document.getElementById("Latitude").value;

    let response = await fetch(`/predict?MedInc=${MedInc}&HouseAge=${HouseAge}&AveRooms=${AveRooms}&Population=${Population}&AveOccup=${AveOccup}&Latitude=${Latitude}`);

    let data = await response.text();

    document.getElementById("result").innerHTML = "💎 " + data;
}
</script>

</body>
</html>
    """

# ================= PREDICTION API =================
@app.get("/predict")
def predict(MedInc:float,HouseAge:float,AveRooms:float,
            Population:float,AveOccup:float,Latitude:float):

    input_data = [[MedInc,HouseAge,AveRooms,
                   Population,AveOccup,Latitude]]

    prediction = Model.predict(input_data)

    return f"The Predicted value is {round(prediction[0],4)}"


# ================= RUN SERVER =================
if __name__ == "__main__":
    uvicorn.run(app,host="0.0.0.0",port=8000)