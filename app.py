from flask import Flask, request, render_template_string, redirect, url_for, session, jsonify
import joblib
import pandas as pd
import sqlite3
import requests
from werkzeug.security import check_password_hash, generate_password_hash
from stage_diagnosis import get_criteria_for_stage, diagnose
app = Flask(__name__)
app.secret_key = "corimaru-dev-secret-key"  # temporary, for learning only

model = joblib.load("fertilizer_model.pkl")
stage_map = {"vegetative": 0, "tillering": 1, "flowering": 2}
water_level_map = {"low": 0, "medium": 1, "high": 2}
feature_labels = {
    "growth_stage_code": "Growth Stage",
    "rainfall_mm": "Rainfall",
    "soil_ph": "Soil pH",
    "water_level_code": "Water Level",
}

DISTRICT = "Bugesera"

BUGESERA_GEOJSON = r'''{"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"Prov_ID": 5, "Prov_Name": "Eastern Province", "Dist_ID": 57, "District": "Bugesera"}, "geometry": {"type": "Polygon", "coordinates": [[[30.222049181324675, -2.066196614082401], [30.231663856701797, -2.070654451841449], [30.233212682619296, -2.068765145295117], [30.236983616400835, -2.07125101981859], [30.238253567048616, -2.068685447375457], [30.241630760551228, -2.075111080911483], [30.244863352961545, -2.073650275239856], [30.24199936298038, -2.077352580856882], [30.246223345531117, -2.086996012955581], [30.244590618262517, -2.090387997607934], [30.249660312473626, -2.09089124113774], [30.24621338374078, -2.094915979788539], [30.253012855558893, -2.100215008315956], [30.249839632792945, -2.102009082053371], [30.252848223866465, -2.107866870159853], [30.260727202298593, -2.106286303569959], [30.269026874590622, -2.112598925599798], [30.270680602827667, -2.122909826427247], [30.267462804265108, -2.122561149377418], [30.270081218173743, -2.124852064371225], [30.265221305219196, -2.126894716118102], [30.267931029993175, -2.127821203085944], [30.266287262647094, -2.133270538904185], [30.270341887568236, -2.132901935575774], [30.266436695797037, -2.138032480614356], [30.269634569879546, -2.137843198504754], [30.266327111606984, -2.14541448828794], [30.27058098042806, -2.145344752158564], [30.273958174830053, -2.149628508149021], [30.259589411522196, -2.173618704339674], [30.26936878963801, -2.178113649924853], [30.266097511990665, -2.188584621083351], [30.274280597072046, -2.193644635891189], [30.27176648563477, -2.195265452538422], [30.275999469500103, -2.195548953021671], [30.278796695611106, -2.209185994637892], [30.29346607350055, -2.203029138783677], [30.292727249862764, -2.205620371582768], [30.296437521674477, -2.203505646368455], [30.297411704186914, -2.207053932293093], [30.298677544033524, -2.204052963873095], [30.304695742414594, -2.207404620226896], [30.30759889607236, -2.203637209989153], [30.309977842103816, -2.206676952679175], [30.3124683984978, -2.202702025677922], [30.315068538182516, -2.205431674931731], [30.32248696390229, -2.197964628264913], [30.32735554632149, -2.201787060824074], [30.32189266041803, -2.2085797373648], [30.333933557387805, -2.217293807363262], [30.3335873552723, -2.231971712624272], [30.335825238144363, -2.238728192352141], [30.33841647094357, -2.237903710088062], [30.34009756015433, -2.246758873822898], [30.334476082405445, -2.249093124448108], [30.33728784425864, -2.267005016068538], [30.33491509365677, -2.270015725944972], [30.333137635793378, -2.268484542027807], [30.334647405053772, -2.271943088202931], [30.329133004184822, -2.273988236467915], [30.328147907500068, -2.288282847974983], [30.343331247039544, -2.300243207957578], [30.344345973687833, -2.307386664163175], [30.353615740174348, -2.311437395019709], [30.359355724287415, -2.324999873844945], [30.359003454445993, -2.341672684047069], [30.362817006200032, -2.342645608408077], [30.366513029152998, -2.349926583544914], [30.374172126042875, -2.347667838200096], [30.374361650969437, -2.356014372365337], [30.28007550997694, -2.375972102030858], [30.254797486414986, -2.373902647788838], [30.2424480842119, -2.360018493158861], [30.22574426718421, -2.369655309844575], [30.215464996412546, -2.371225753665499], [30.214215778735362, -2.382504399658217], [30.199046715034058, -2.388464949697607], [30.19686950852099, -2.409701638519778], [30.183734883058545, -2.429367884420174], [30.164389865100357, -2.427047909633302], [30.138655994079045, -2.437719792034727], [30.126485051543963, -2.437291489010931], [30.097681675668976, -2.423657177736458], [30.063024825735113, -2.394032888107233], [30.047249000241205, -2.363302148175535], [30.034542677802502, -2.351702276938511], [30.01858839174099, -2.344242665866261], [29.997601547173755, -2.344028514804052], [29.95920898720504, -2.326913975599439], [29.966184823271018, -2.317638674685043], [29.961243561241414, -2.303970504834865], [29.961534058450123, -2.290225793685352], [29.966902102749994, -2.287243932261617], [29.973461195677825, -2.274370562551383], [29.973266796425605, -2.263966540523313], [29.979244386819115, -2.255918726068217], [29.979348824188943, -2.24825522519842], [29.984533208940494, -2.24325481385847], [29.983716950077334, -2.230461327328328], [29.99028737266411, -2.218481633720387], [29.988764627985347, -2.202304925531848], [29.98427519974069, -2.198140130962145], [29.986440108923997, -2.190031467478207], [29.981687789959718, -2.171587392144261], [29.983317542270754, -2.155474035798079], [29.986121318144455, -2.146503193167803], [29.988691665088307, -2.144095505702921], [29.99376642248251, -2.145559856502132], [30.00334051685155, -2.139065849309417], [30.00970597854814, -2.131503160642296], [30.011280009764786, -2.121799956003144], [30.018133869882263, -2.118183603990019], [30.020810132681557, -2.111764071454672], [30.015634846371142, -2.103941662177931], [30.01757613463104, -2.098219374024836], [30.01486288181661, -2.093468463398835], [30.01934642939426, -2.074182665797366], [30.02450939679136, -2.068171968661261], [30.027815673354667, -2.069451828039291], [30.027198892215207, -2.063926825062822], [30.039352803389246, -2.068907937851009], [30.040289840303956, -2.065664539187082], [30.036589928682304, -2.065625920499713], [30.039853766238426, -2.061876143269217], [30.03849103253509, -2.059232441324014], [30.045229274011888, -2.059553162048758], [30.046707138024033, -2.054670429696444], [30.05799022846645, -2.055771177397787], [30.05448209996905, -2.064537842447407], [30.062288779203868, -2.066697499589907], [30.064542157394722, -2.071070569950734], [30.071417879131957, -2.068509448252371], [30.073157947681292, -2.064179201808656], [30.076877176740425, -2.069253294603811], [30.079099201866825, -2.062395247242819], [30.08163515064166, -2.064792391055846], [30.090093725944822, -2.059251218269083], [30.09134232398912, -2.064006519385259], [30.094981856027914, -2.061057701751452], [30.096243737958222, -2.064458140031036], [30.101676469593432, -2.055890628949271], [30.104200232554717, -2.060034913580296], [30.11011945424957, -2.056272513465672], [30.11371581703139, -2.060267365846187], [30.118168929752414, -2.054688519559477], [30.119962131147474, -2.059390689628515], [30.11982265888867, -2.056332286905445], [30.12570037057577, -2.055365951877092], [30.123608303780262, -2.049567937210497], [30.127921946940432, -2.052815622942603], [30.132903057929862, -2.043859584052541], [30.134726144695886, -2.047645228944134], [30.13711707869032, -2.046091122207486], [30.134686295736003, -2.042953022463962], [30.138202960598278, -2.043331585784017], [30.13724658646089, -2.039545941791687], [30.147218772928053, -2.040940653588166], [30.152737843976407, -2.034365586002934], [30.157539636445104, -2.035620825540548], [30.157958049624423, -2.030799109491284], [30.16160422225721, -2.03202446275867], [30.162431086825276, -2.029474133824181], [30.16558911194812, -2.033877436694297], [30.166665032065733, -2.030051942842817], [30.171945009354715, -2.031307182380488], [30.17260251719245, -2.02821889428651], [30.175372015406307, -2.03519244967174], [30.18099070885421, -2.033618419354468], [30.189697692194784, -2.042554532865324], [30.193782202486716, -2.053582714070955], [30.19075368693319, -2.055744516096468], [30.192666434308588, -2.060456647955903], [30.195097215464155, -2.061751736453346], [30.19913191680467, -2.057039604593967], [30.200945040880978, -2.066473829203744], [30.204830308172287, -2.065308248476811], [30.203923745684506, -2.067938275331073], [30.206802828088087, -2.068037898629996], [30.20466094964314, -2.073547008787386], [30.20806803121468, -2.079743509455341], [30.210867414799395, -2.075629111993862], [30.221796492514216, -2.072430719002455], [30.222049181324675, -2.066196614082401]]]}}]}'''

BUGESERA_CENTER_LAT = -2.2398
BUGESERA_CENTER_LON = 30.1500
MWOGO_LAT = -2.08604
MWOGO_LON = 30.14017

SECURITY_QUESTIONS = [
    "What is your mother's maiden name?",
    "What was the name of your first school?",
    "What is your favorite crop to grow?",
    "What district were you born in?",
]

HEAD_ASSETS = """
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.4/dist/chart.umd.min.js"></script>
<style>
    body { background-color: #f4f7f4; }
    .navbar-brand { font-weight: 700; }
    .card { box-shadow: 0 2px 8px rgba(0,0,0,0.08); border: none; }
    footer { color: #6c757d; font-size: 0.85rem; }
    #map { height: 520px; width: 100%; border-radius: 8px; }
</style>
"""


def navbar(username, role):
    return f"""
    <nav class="navbar navbar-dark bg-success mb-4">
        <div class="container">
            <span class="navbar-brand">CORIMARU Fertilizer Recommendation System</span>
            <span class="text-white">
                {username} ({role}) &nbsp;
                <a href="/logout" class="text-white">Log out</a>
            </span>
        </div>
    </nav>
    """


def get_weather_data(latitude, longitude):
    """Fetches live rainfall and temperature for ANY given coordinates.
    This genuinely works for any location on Earth, not just Bugesera."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude, "longitude": longitude,
        "daily": "precipitation_sum,temperature_2m_max",
        "past_days": 7, "forecast_days": 1, "timezone": "Africa/Kigali"
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        if "daily" not in data:
            raise ValueError("Missing 'daily' key in weather response")
        daily_dates = data["daily"]["time"][:-1]
        daily_rainfall = data["daily"]["precipitation_sum"][:-1]
        daily_temps = data["daily"]["temperature_2m_max"][:-1]
        total_rainfall = sum(daily_rainfall)
        latest_temp = daily_temps[-1] if daily_temps else None
        short_labels = [d[5:].replace("-", "/") for d in daily_dates]
        return {
            "total_rainfall": total_rainfall, "daily_labels": short_labels,
            "daily_values": daily_rainfall, "latest_temp": latest_temp,
        }
    except Exception as e:
        print("Weather API error, using fallback values:", e)
        return {"total_rainfall": 0, "daily_labels": [f"Day {i+1}" for i in range(7)],
                "daily_values": [0]*7, "latest_temp": None}


def get_latest_soil_update():
    """Checks for the most recent soil information update, if any exists."""
    connection = sqlite3.connect("corimaru.db")
    cursor = connection.cursor()
    cursor.execute("SELECT soil_ph, soil_moisture, recorded_at FROM sensor_readings ORDER BY id DESC LIMIT 1")
    row = cursor.fetchone()
    connection.close()
    if row is None:
        return None
    return {"soil_ph": row[0], "soil_moisture": row[1], "recorded_at": row[2]}


def get_soil_info_bugesera():
    """Returns soil info for Bugesera specifically. Prefers a Soil Information
    Update if one has been received; falls back to the Soil Database (the
    static district value) if no update is available yet."""
    update = get_latest_soil_update()

    connection = sqlite3.connect("corimaru.db")
    cursor = connection.cursor()
    cursor.execute("SELECT average_ph, soil_type, fertility_status FROM soil_data WHERE district = ?", (DISTRICT,))
    row = cursor.fetchone()
    connection.close()

    static_soil_type = row[1] if row else "Unknown"
    static_fertility = row[2] if row else "Unknown"

    if update is not None:
        return {
            "ph": update["soil_ph"], "soil_type": static_soil_type, "fertility_status": static_fertility,
            "source": "Soil Information Update", "recorded_at": update["recorded_at"], "moisture": update["soil_moisture"],
        }
    else:
        return {
            "ph": row[0] if row else None, "soil_type": static_soil_type, "fertility_status": static_fertility,
            "source": "Soil Database", "recorded_at": None, "moisture": None,
        }


def get_soil_info_generic():
    """Returns a clearly-labeled generic soil estimate for locations outside
    Bugesera, where no real district-level soil record exists in this system."""
    return {
        "ph": 6.0,
        "soil_type": "Not available for this location",
        "fertility_status": "Not available for this location",
        "source": "Generic Rwanda Average (no specific record for this location)",
        "recorded_at": None,
        "moisture": None,
    }


def get_feature_importance():
    columns = ["growth_stage_code", "rainfall_mm", "soil_ph", "water_level_code"]
    importances = model.feature_importances_
    results = []
    for col, imp in zip(columns, importances):
        results.append({"label": feature_labels[col], "percent": round(imp * 100, 1)})
    results.sort(key=lambda r: r["percent"], reverse=True)
    return results


# ---------- Templates ----------

LOGIN_PAGE = """
<!DOCTYPE html>
<html>
<head><title>CORIMARU Login</title>""" + HEAD_ASSETS + """</head>
<body>
    <div class="container d-flex justify-content-center align-items-center" style="min-height: 100vh;">
        <div class="card p-4" style="width: 100%; max-width: 420px;">
            <h3 class="text-center text-success mb-3">CORIMARU</h3>
            <p class="text-center text-muted">Fertilizer Recommendation System</p>
            {% if error %}<div class="alert alert-danger">{{ error }}</div>{% endif %}
            {% if message %}<div class="alert alert-success">{{ message }}</div>{% endif %}
            <form method="POST" action="/login">
                <div class="mb-3">
                    <label class="form-label">Username</label>
                    <input type="text" name="username" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input type="password" name="password" class="form-control" required>
                </div>
                <button type="submit" class="btn btn-success w-100">Log In</button>
            </form>
            <div class="d-flex justify-content-between mt-3">
                <a href="/register">Create Account</a>
                <a href="/forgot-password">Forgot Password?</a>
            </div>
        </div>
    </div>
</body>
</html>
"""

REGISTER_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Create Account</title>""" + HEAD_ASSETS + """</head>
<body>
    <div class="container d-flex justify-content-center align-items-center" style="min-height: 100vh;">
        <div class="card p-4" style="width: 100%; max-width: 460px;">
            <h3 class="text-center text-success mb-3">Create Account</h3>
            {% if error %}<div class="alert alert-danger">{{ error }}</div>{% endif %}
            <form method="POST" action="/register">
                <div class="mb-3">
                    <label class="form-label">Username</label>
                    <input type="text" name="username" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input type="password" name="password" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">Confirm Password</label>
                    <input type="password" name="confirm_password" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">Role</label>
                    <select name="role" class="form-select" required>
                        <option value="farmer">Farmer</option>
                        <option value="agronomist">Agronomist / Extension Officer</option>
                        <option value="cooperative_management">Cooperative Management Staff</option>
                        <option value="system_admin">System Administrator</option>
                    </select>
                </div>
                <div class="mb-3">
                    <label class="form-label">Security Question</label>
                    <select name="security_question" class="form-select" required>
                        {% for q in questions %}
                        <option value="{{ q }}">{{ q }}</option>
                        {% endfor %}
                    </select>
                </div>
                <div class="mb-3">
                    <label class="form-label">Your Answer</label>
                    <input type="text" name="security_answer" class="form-control" required>
                </div>
                <button type="submit" class="btn btn-success w-100">Create Account</button>
            </form>
            <p class="text-center mt-3"><a href="/login">Back to login</a></p>
        </div>
    </div>
</body>
</html>
"""

FORGOT_PASSWORD_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Forgot Password</title>""" + HEAD_ASSETS + """</head>
<body>
    <div class="container d-flex justify-content-center align-items-center" style="min-height: 100vh;">
        <div class="card p-4" style="width: 100%; max-width: 420px;">
            <h3 class="text-center text-success mb-3">Forgot Password</h3>
            {% if error %}<div class="alert alert-danger">{{ error }}</div>{% endif %}
            <form method="POST" action="/forgot-password">
                <div class="mb-3">
                    <label class="form-label">Username</label>
                    <input type="text" name="username" class="form-control" required>
                </div>
                <button type="submit" class="btn btn-success w-100">Continue</button>
            </form>
            <p class="text-center mt-3"><a href="/login">Back to login</a></p>
        </div>
    </div>
</body>
</html>
"""

RESET_PASSWORD_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Reset Password</title>""" + HEAD_ASSETS + """</head>
<body>
    <div class="container d-flex justify-content-center align-items-center" style="min-height: 100vh;">
        <div class="card p-4" style="width: 100%; max-width: 460px;">
            <h3 class="text-center text-success mb-3">Reset Password</h3>
            {% if error %}<div class="alert alert-danger">{{ error }}</div>{% endif %}
            <form method="POST" action="/reset-password">
                <div class="mb-3">
                    <label class="form-label">Security Question</label>
                    <p class="form-control-plaintext">{{ security_question }}</p>
                </div>
                <div class="mb-3">
                    <label class="form-label">Your Answer</label>
                    <input type="text" name="security_answer" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">New Password</label>
                    <input type="password" name="new_password" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">Confirm New Password</label>
                    <input type="password" name="confirm_new_password" class="form-control" required>
                </div>
                <button type="submit" class="btn btn-success w-100">Reset Password</button>
            </form>
        </div>
    </div>
</body>
</html>
"""

MAP_FORM_PAGE = """
<!DOCTYPE html>
<html>
<head><title>CORIMARU Fertilizer Recommendation</title>""" + HEAD_ASSETS + """</head>
<body>
    """ + "{{ navbar_html | safe }}" + """
    <div class="container">
        <div class="card p-3 mb-3">
            <h5 class="mb-1">Rwanda Map &mdash; CORIMARU, Bugesera District</h5>
            <p class="text-muted mb-2">
                Click <strong>anywhere on the map</strong> to get a fertilizer recommendation for that location.
                Bugesera District is highlighted in green and uses real stored soil data; other locations use
                live weather for that exact spot plus a generic soil estimate.
            </p>
<p class="mb-2"><a href="/diagnose" class="btn btn-outline-warning btn-sm">My crop looks stunted — diagnose symptoms</a></p>
            <div id="map"></div>
        </div>
    </div>

    <div class="modal fade" id="recommendModal" tabindex="-1">
        <div class="modal-dialog">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title">Get a Fertilizer Recommendation</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                </div>
                <form method="POST" action="/recommend">
                    <div class="modal-body">
                        <div id="locationInfo" class="alert alert-secondary py-2 small"></div>
                        <input type="hidden" name="clicked_lat" id="clickedLat">
                        <input type="hidden" name="clicked_lng" id="clickedLng">
                        <input type="hidden" name="is_bugesera" id="isBugesera">

                        <div class="mb-3">
                            <label class="form-label">Farmer name</label>
                            <input type="text" name="farmer_name" class="form-control" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Growth stage</label>
                            <select name="growth_stage" class="form-select" required>
                                <option value="vegetative">Vegetative</option>
                                <option value="tillering">Tillering</option>
                                <option value="flowering">Flowering</option>
                            </select>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Water level in the field</label>
                            <select name="water_level" class="form-select" required>
                                <option value="low">Low</option>
                                <option value="medium">Medium</option>
                                <option value="high">High</option>
                            </select>
                        </div>

<div class="mb-3">
    <label class="form-label">Season</label>
    <select name="season" class="form-select" required>
        <option value="A">Season A (Sept–Feb)</option>
        <option value="B">Season B (Feb–June)</option>
    </select>
</div>                    </div>
                    <div class="modal-footer">
                        <button type="submit" class="btn btn-success w-100">Get Recommendation</button>
                    </div>
                </form>
            </div>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        const bugeseraShape = """ + BUGESERA_GEOJSON + """;
        const bugeseraRing = bugeseraShape.features[0].geometry.coordinates[0]; // array of [lng, lat]

        // Standard ray-casting point-in-polygon test.
        function pointInPolygon(lng, lat, ring) {
            let inside = false;
            for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
                const xi = ring[i][0], yi = ring[i][1];
                const xj = ring[j][0], yj = ring[j][1];
                const intersect = ((yi > lat) !== (yj > lat)) &&
                    (lng < (xj - xi) * (lat - yi) / (yj - yi) + xi);
                if (intersect) inside = !inside;
            }
            return inside;
        }

        const map = L.map('map').setView([""" + str(BUGESERA_CENTER_LAT) + """, """ + str(BUGESERA_CENTER_LON) + """], 9);
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            attribution: '&copy; OpenStreetMap contributors'
        }).addTo(map);
        const districtLayer = L.geoJSON(bugeseraShape, {
            style: { color: '#198754', weight: 3, fillColor: '#198754', fillOpacity: 0.15 }
        }).addTo(map);
        districtLayer.bindTooltip("Bugesera District", {permanent: false});

        const corimaruIcon = L.divIcon({
            className: '',
            html: '<div style="background:#198754;width:22px;height:22px;border-radius:50%;border:3px solid white;box-shadow:0 0 6px rgba(0,0,0,0.5);"></div>',
            iconSize: [22, 22], iconAnchor: [11, 11]
        });
        const marker = L.marker([""" + str(MWOGO_LAT) + """, """ + str(MWOGO_LON) + """], {icon: corimaruIcon}).addTo(map);
        marker.bindPopup("<strong>CORIMARU</strong><br>Rice Farming Cooperative<br>Rurambi Marshland, Mwogo Sector<br>Click to get a fertilizer recommendation.");

        let clickMarker = null;

        function openRecommendationFor(lat, lng) {
            const inside = pointInPolygon(lng, lat, bugeseraRing);

            document.getElementById('clickedLat').value = lat;
            document.getElementById('clickedLng').value = lng;
            document.getElementById('isBugesera').value = inside ? "yes" : "no";

            const infoBox = document.getElementById('locationInfo');
            if (inside) {
                infoBox.className = "alert alert-success py-2 small";
                infoBox.innerHTML = "<strong>Location:</strong> " + lat.toFixed(4) + ", " + lng.toFixed(4) +
                    "<br><strong>Inside Bugesera District</strong> &mdash; will use CORIMARU's real soil data.";
            } else {
                infoBox.className = "alert alert-warning py-2 small";
                infoBox.innerHTML = "<strong>Location:</strong> " + lat.toFixed(4) + ", " + lng.toFixed(4) +
                    "<br><strong>Outside Bugesera District</strong> &mdash; will use live weather for this exact spot, " +
                    "plus a generic soil estimate (no specific record exists for this location).";
            }

            const modal = new bootstrap.Modal(document.getElementById('recommendModal'));
            modal.show();
        }

        marker.on('click', function(e) {
            L.DomEvent.stopPropagation(e);
            openRecommendationFor(""" + str(MWOGO_LAT) + """, """ + str(MWOGO_LON) + """);
        });

        map.on('click', function(e) {
            if (clickMarker) { map.removeLayer(clickMarker); }
            clickMarker = L.marker(e.latlng).addTo(map);
            openRecommendationFor(e.latlng.lat, e.latlng.lng);
        });
    </script>
</body>
</html>
"""

RESULT_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Recommendation Result</title>""" + HEAD_ASSETS + """</head>
<body>
    """ + "{{ navbar_html | safe }}" + """
    <div class="container">

        <div class="card p-4 mx-auto mb-4" style="max-width: 700px;">
            <h5 class="mb-3">{{ location_label }} &mdash; Live Weather &amp; Soil Snapshot</h5>

            {% if soil_source == "Soil Information Update" %}
            <div class="alert alert-success py-2 mb-3">
                <strong>Soil pH source: Soil Information Update</strong><br>
                Reading recorded at: {{ soil_recorded_at }}
                {% if soil_moisture %} &nbsp;|&nbsp; Soil moisture: {{ soil_moisture }}%{% endif %}
            </div>
            {% elif soil_source == "Soil Database" %}
            <div class="alert alert-warning py-2 mb-3">
                <strong>Soil pH source: Soil Database</strong><br>
                No soil information update has been received yet; using Bugesera's stored soil database value.
            </div>
            {% else %}
            <div class="alert alert-secondary py-2 mb-3">
                <strong>Soil pH source: {{ soil_source }}</strong><br>
                This location is outside Bugesera District, so no specific soil record exists in this system yet.
                Weather data above is genuinely live for this exact location.
            </div>
            {% endif %}

            <div class="row mb-3">
                <div class="col-6">
                    <div class="border rounded p-2 text-center">
                        <div class="text-muted small">Soil Type</div>
                        <div class="fw-bold">{{ soil_type }}</div>
                    </div>
                </div>
                <div class="col-6">
                    <div class="border rounded p-2 text-center">
                        <div class="text-muted small">Fertility Status</div>
                        <div class="fw-bold">{{ fertility_status }}</div>
                    </div>
                </div>
            </div>
            <div class="row mb-3">
                <div class="col-3">
                    <div class="border rounded p-2 text-center">
                        <div class="text-muted small">Soil pH</div>
                        <div class="fw-bold">{{ soil_ph }}</div>
                    </div>
                </div>
                <div class="col-3">
                    <div class="border rounded p-2 text-center">
                        <div class="text-muted small">Water Level</div>
                        <div class="fw-bold">{{ water_level | capitalize }}</div>
                    </div>
                </div>
                <div class="col-3">
                    <div class="border rounded p-2 text-center">
                        <div class="text-muted small">Total Rainfall (7d)</div>
                        <div class="fw-bold">{{ rainfall }} mm</div>
                    </div>
                </div>
                <div class="col-3">
                    <div class="border rounded p-2 text-center">
                        <div class="text-muted small">Today's Max Temp</div>
                        <div class="fw-bold">{{ latest_temp }}&deg;C</div>
                    </div>
                </div>
            </div>
            <canvas id="rainfallChart" height="120"></canvas>
        </div>

        <div class="card p-4 mx-auto mb-4" style="max-width: 700px;">
            <h4>Recommendation for {{ farmer_name }}</h4>
            <p><strong>Growth stage:</strong> {{ growth_stage }}</p>
<p><strong>Water level:</strong> {{ water_level | capitalize }}</p>
<p><strong>Season:</strong> Season {{ season }}</p>
            <div class="alert alert-success text-center fs-5">
                Recommended fertilizer: <strong>{{ fertilizer }}</strong>
            </div>
        </div>

        <div class="card p-4 mx-auto mb-4" style="max-width: 700px;">
            <h5 class="mb-1">Why this recommendation?</h5>
            <p class="text-muted small">
                This shows what the AI model has learned matters most overall, based on its training data,
                not a one-off explanation invented just for this answer.
            </p>
            <p>
                <strong>{{ top_factor_label }}</strong> was the most influential factor
                ({{ top_factor_percent }}%), based on how the model was trained.
            </p>
            <canvas id="explainChart" height="100"></canvas>
        </div>

        <div class="card p-4 mx-auto" style="max-width: 700px;">
            <h5>Give Feedback on This Recommendation</h5>
            <form method="POST" action="/feedback">
                <input type="hidden" name="recommendation_id" value="{{ recommendation_id }}">
                <input type="hidden" name="farmer_name" value="{{ farmer_name }}">
                <div class="mb-3">
                    <label class="form-label">How well did this work? (1 = poor, 5 = excellent)</label>
                    <select name="outcome_rating" class="form-select" required>
                        <option value="1">1 - Poor</option>
                        <option value="2">2 - Below Average</option>
                        <option value="3">3 - Average</option>
                        <option value="4">4 - Good</option>
                        <option value="5">5 - Excellent</option>
                    </select>
                </div>
                <div class="mb-3">
                    <label class="form-label">Comments</label>
                    <textarea name="comments" class="form-control" rows="3"></textarea>
                </div>
                <button type="submit" class="btn btn-success w-100">Submit Feedback</button>
            </form>
        </div>

        <p class="text-center mt-4"><a href="/">Back to map</a></p>
    </div>

    <script>
        const ctx = document.getElementById('rainfallChart');
        new Chart(ctx, {
            type: 'bar',
            data: {
                labels: {{ daily_labels | tojson }},
                datasets: [{ label: 'Daily Rainfall (mm)', data: {{ daily_values | tojson }}, backgroundColor: '#198754' }]
            },
            options: { plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true } } }
        });
        const explainCtx = document.getElementById('explainChart');
        new Chart(explainCtx, {
            type: 'bar',
            data: {
                labels: {{ importance_labels | tojson }},
                datasets: [{ label: 'Importance (%)', data: {{ importance_values | tojson }}, backgroundColor: '#0d6efd' }]
            },
            options: { indexAxis: 'y', plugins: { legend: { display: false } }, scales: { x: { beginAtZero: true, max: 100 } } }
        });
    </script>
</body>
</html>
"""

FEEDBACK_THANKS_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Feedback Received</title>""" + HEAD_ASSETS + """</head>
<body>
    """ + "{{ navbar_html | safe }}" + """
    <div class="container text-center">
        <div class="card p-4 mx-auto" style="max-width: 500px;">
            <h4 class="text-success">Thank you, {{ farmer_name }}!</h4>
            <p>Your feedback has been recorded.</p>
            <a href="/" class="btn btn-success">Back to map</a>
        </div>
    </div>
</body>
</html>
"""

MANAGEMENT_DASHBOARD = """
<!DOCTYPE html>
<html>
<head><title>Cooperative Management Dashboard</title>""" + HEAD_ASSETS + """</head>
<body>
    """ + "{{ navbar_html | safe }}" + """
    <div class="container">
        <h4>Cooperative Management Dashboard</h4>
        <p class="text-muted">Total recommendations recorded: {{ records|length }}</p>
        <div class="table-responsive">
            <table class="table table-striped table-bordered table-hover bg-white">
                <thead class="table-success">
                    <tr><th>ID</th><th>Farmer</th><th>Growth Stage</th><th>Water Level</th><th>Rainfall (mm)</th><th>Soil pH</th><th>Fertilizer Recommended</th></tr>
                </thead>
                <tbody>
                    {% for row in records %}
                    <tr><td>{{ row[0] }}</td><td>{{ row[1] }}</td><td>{{ row[2] }}</td><td>{{ row[6] }}</td><td>{{ row[3] }}</td><td>{{ row[4] }}</td><td>{{ row[5] }}</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        <h5 class="mt-4">Farmer Feedback</h5>
        <div class="table-responsive mb-4">
            <table class="table table-striped table-bordered table-hover bg-white">
                <thead class="table-success">
                    <tr><th>ID</th><th>Recommendation ID</th><th>Farmer</th><th>Rating (1-5)</th><th>Comments</th></tr>
                </thead>
                <tbody>
                    {% for row in feedback %}
                    <tr><td>{{ row[0] }}</td><td>{{ row[1] }}</td><td>{{ row[2] }}</td><td>{{ row[3] }}</td><td>{{ row[4] }}</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</body>
</html>
"""

AGRONOMIST_DASHBOARD = """
<!DOCTYPE html>
<html>
<head><title>Agronomist Dashboard</title>""" + HEAD_ASSETS + """</head>
<body>
    """ + "{{ navbar_html | safe }}" + """
    <div class="container">
        <h4>Agronomist Dashboard</h4>
        <p class="text-muted">Review recommendations below and validate against agronomic judgment.</p>
        <div class="table-responsive">
            <table class="table table-striped table-bordered table-hover bg-white">
                <thead class="table-success">
                    <tr><th>ID</th><th>Farmer</th><th>Growth Stage</th><th>Water Level</th><th>Rainfall (mm)</th><th>Soil pH</th><th>Fertilizer Recommended</th></tr>
                </thead>
                <tbody>
                    {% for row in records %}
                    <tr><td>{{ row[0] }}</td><td>{{ row[1] }}</td><td>{{ row[2] }}</td><td>{{ row[6] }}</td><td>{{ row[3] }}</td><td>{{ row[4] }}</td><td>{{ row[5] }}</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        <h5 class="mt-4">Farmer Feedback</h5>
        <div class="table-responsive mb-4">
            <table class="table table-striped table-bordered table-hover bg-white">
                <thead class="table-success">
                    <tr><th>ID</th><th>Recommendation ID</th><th>Farmer</th><th>Rating (1-5)</th><th>Comments</th></tr>
                </thead>
                <tbody>
                    {% for row in feedback %}
                    <tr><td>{{ row[0] }}</td><td>{{ row[1] }}</td><td>{{ row[2] }}</td><td>{{ row[3] }}</td><td>{{ row[4] }}</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</body>
</html>
"""

ADMIN_DASHBOARD = """
<!DOCTYPE html>
<html>
<head><title>System Administrator Dashboard</title>""" + HEAD_ASSETS + """</head>
<body>
    """ + "{{ navbar_html | safe }}" + """
    <div class="container">
        <h4>System Administrator Dashboard</h4>
        <p class="text-muted">Total users: {{ users|length }}</p>
        <div class="table-responsive mb-4">
            <table class="table table-striped table-bordered table-hover bg-white">
                <thead class="table-success"><tr><th>ID</th><th>Username</th><th>Role</th></tr></thead>
                <tbody>
                    {% for row in users %}
                    <tr><td>{{ row[0] }}</td><td>{{ row[1] }}</td><td>{{ row[2] }}</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>

        <h5>Soil Database</h5>
        <div class="table-responsive mb-4">
            <table class="table table-striped table-bordered table-hover bg-white">
                <thead class="table-success"><tr><th>District</th><th>Soil Type</th><th>Average pH</th><th>Fertility Status</th></tr></thead>
                <tbody>
                    {% for row in soil_data %}
                    <tr><td>{{ row[0] }}</td><td>{{ row[1] }}</td><td>{{ row[2] }}</td><td>{{ row[3] }}</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>

        <h5>Soil Information Updates</h5>
        <p class="text-muted small">Most recent soil information updates received, newest first.</p>
        <div class="table-responsive mb-4">
            <table class="table table-striped table-bordered table-hover bg-white">
                <thead class="table-success"><tr><th>ID</th><th>Soil pH</th><th>Soil Moisture (%)</th><th>Recorded At</th></tr></thead>
                <tbody>
                    {% for row in sensor_readings %}
                    <tr><td>{{ row[0] }}</td><td>{{ row[1] }}</td><td>{{ row[2] }}</td><td>{{ row[3] }}</td></tr>
                    {% endfor %}
                    {% if sensor_readings|length == 0 %}
                    <tr><td colspan="4" class="text-center text-muted">No updates received yet.</td></tr>
                    {% endif %}
                </tbody>
            </table>
        </div>
    </div>
</body>
</html>
"""
DIAGNOSE_START_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Diagnose Stunted Crop</title>""" + HEAD_ASSETS + """</head>
<body>
    """ + "{{ navbar_html | safe }}" + """
    <div class="container">
        <div class="card p-4 mx-auto" style="max-width: 500px;">
            <h5 class="mb-3">Diagnose a Stunted Crop</h5>
            <p class="text-muted small">
                If your rice isn't growing as expected for its stage, select the stage below
                and we'll ask what symptoms you're seeing to suggest a fertilizer.
            </p>
            <form method="GET" action="/diagnose/checklist">
                <div class="mb-3">
                    <label class="form-label">Farmer name</label>
                    <input type="text" name="farmer_name" class="form-control" required>
                </div>
                <div class="mb-3">
                    <label class="form-label">Growth stage</label>
                    <select name="stage" class="form-select" required>
                        <option value="vegetative">Vegetative</option>
                        <option value="tillering">Tillering</option>
                        <option value="flowering">Flowering</option>
                    </select>
                </div>
                <button type="submit" class="btn btn-success w-100">Continue</button>
            </form>
        </div>
    </div>
</body>
</html>
"""

DIAGNOSE_CHECKLIST_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Symptom Checklist</title>""" + HEAD_ASSETS + """</head>
<body>
    """ + "{{ navbar_html | safe }}" + """
    <div class="container">
        <div class="card p-4 mx-auto" style="max-width: 600px;">
            <h5 class="mb-3">Diagnosis for {{ farmer_name }} &mdash; {{ stage | capitalize }} Stage &mdash; Season {{ season }}</h5>
            <p class="text-muted small">Tick everything you observe on the crop. Leave all unticked if it looks healthy.</p>
            <form method="POST" action="/diagnose/submit">
                <input type="hidden" name="farmer_name" value="{{ farmer_name }}">
                <input type="hidden" name="stage" value="{{ stage }}">
<input type="hidden" name="season" value="{{ season }}">
                {% for c in criteria %}
                <div class="form-check mb-2">
                    <input class="form-check-input" type="checkbox" name="criteria_ids" value="{{ c[0] }}" id="c{{ c[0] }}">
                    <label class="form-check-label" for="c{{ c[0] }}">
                        {{ c[1] }}<br><span class="text-muted small">{{ c[2] }}</span>
                    </label>
                </div>
                {% endfor %}
                <button type="submit" class="btn btn-success w-100 mt-3">Get Recommendation</button>
            </form>
        </div>
    </div>
</body>
</html>
"""

DIAGNOSE_RESULT_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Diagnosis Result</title>""" + HEAD_ASSETS + """</head>
<body>
    """ + "{{ navbar_html | safe }}" + """
    <div class="container">
        <div class="card p-4 mx-auto" style="max-width: 600px;">
            <h5 class="mb-3">Diagnosis for {{ farmer_name }} &mdash; {{ stage | capitalize }} Stage</h5>

            {% if status == "normal" %}
            <div class="alert alert-success">{{ message }}</div>

            {% elif recommendations|length == 1 %}
            <div class="alert alert-warning">
                Likely deficiency: <strong>{{ recommendations[0].deficiency_type }}</strong>
            </div>
            <div class="alert alert-success text-center fs-5">
                Recommended fertilizer: <strong>{{ recommendations[0].fertilizer_recommended }}</strong><br>
                <span class="fs-6">{{ recommendations[0].quantity_kg_per_ha }} kg/ha</span>
            </div>
            <p class="text-muted small">{{ recommendations[0].application_notes }}</p>
{% if recommendations[0].season_notes %}<p class="text-muted small fst-italic">{{ recommendations[0].season_notes }}</p>{% endif %}
            {% else %}
            <div class="alert alert-warning">
                Symptoms point to more than one possible deficiency. Review both options below with an agronomist if unsure.
            </div>
            {% for r in recommendations %}
            <div class="card p-3 mb-2">
                <strong>{{ r.deficiency_type }} deficiency</strong>
                <div>Fertilizer: {{ r.fertilizer_recommended }} &mdash; {{ r.quantity_kg_per_ha }} kg/ha</div>
                <div class="text-muted small">{{ r.application_notes }}</div>
{% if r.season_notes %}<div class="text-muted small fst-italic">{{ r.season_notes }}</div>{% endif %}
            </div>
            {% endfor %}
            {% endif %}

            <p class="text-center mt-3"><a href="/diagnose">Diagnose another crop</a> | <a href="/">Back to map</a></p>
        </div>
    </div>
</body>
</html>
"""
# ---------- Routes ----------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template_string(LOGIN_PAGE, error=None, message=None)
    username = request.form["username"]
    password = request.form["password"]
    connection = sqlite3.connect("corimaru.db")
    cursor = connection.cursor()
    cursor.execute("SELECT role, password FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()
    connection.close()
    if row is None or not check_password_hash(row[1], password):
        return render_template_string(LOGIN_PAGE, error="Incorrect username or password.", message=None)
    session["username"] = username
    session["role"] = row[0]
    return redirect(url_for("home"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template_string(REGISTER_PAGE, error=None, questions=SECURITY_QUESTIONS)
    username = request.form["username"].strip()
    password = request.form["password"]
    confirm_password = request.form["confirm_password"]
    role = request.form["role"]
    security_question = request.form["security_question"]
    security_answer = request.form["security_answer"].strip().lower()
    if password != confirm_password:
        return render_template_string(REGISTER_PAGE, error="Passwords do not match.", questions=SECURITY_QUESTIONS)
    connection = sqlite3.connect("corimaru.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    existing = cursor.fetchone()
    if existing is not None:
        connection.close()
        return render_template_string(REGISTER_PAGE, error="That username is already taken.", questions=SECURITY_QUESTIONS)
    hashed_password = generate_password_hash(password)
    cursor.execute("""
        INSERT INTO users (username, password, role, security_question, security_answer)
        VALUES (?, ?, ?, ?, ?)
    """, (username, hashed_password, role, security_question, security_answer))
    connection.commit()
    connection.close()
    return render_template_string(LOGIN_PAGE, error=None, message="Account created successfully. You can now log in.")


@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "GET":
        return render_template_string(FORGOT_PASSWORD_PAGE, error=None)
    username = request.form["username"].strip()
    connection = sqlite3.connect("corimaru.db")
    cursor = connection.cursor()
    cursor.execute("SELECT security_question FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()
    connection.close()
    if row is None or row[0] is None:
        return render_template_string(FORGOT_PASSWORD_PAGE, error="No account found with that username.")
    session["reset_username"] = username
    return render_template_string(RESET_PASSWORD_PAGE, error=None, security_question=row[0])


@app.route("/reset-password", methods=["POST"])
def reset_password():
    if "reset_username" not in session:
        return redirect(url_for("forgot_password"))
    username = session["reset_username"]
    security_answer = request.form["security_answer"].strip().lower()
    new_password = request.form["new_password"]
    confirm_new_password = request.form["confirm_new_password"]
    connection = sqlite3.connect("corimaru.db")
    cursor = connection.cursor()
    cursor.execute("SELECT security_answer, security_question FROM users WHERE username = ?", (username,))
    row = cursor.fetchone()
    if row is None:
        connection.close()
        session.pop("reset_username", None)
        return redirect(url_for("forgot_password"))
    stored_answer, security_question = row
    if security_answer != stored_answer:
        connection.close()
        return render_template_string(RESET_PASSWORD_PAGE, error="That answer is incorrect.", security_question=security_question)
    if new_password != confirm_new_password:
        connection.close()
        return render_template_string(RESET_PASSWORD_PAGE, error="New passwords do not match.", security_question=security_question)
    hashed_password = generate_password_hash(new_password)
    cursor.execute("UPDATE users SET password = ? WHERE username = ?", (hashed_password, username))
    connection.commit()
    connection.close()
    session.pop("reset_username", None)
    return render_template_string(LOGIN_PAGE, error=None, message="Password reset successfully. You can now log in.")


@app.route("/")
def home():
    if "username" not in session:
        return redirect(url_for("login"))
    role = session["role"]
    username = session["username"]
    nav = navbar(username, role)

    if role == "farmer":
        return render_template_string(MAP_FORM_PAGE, navbar_html=nav)
    elif role == "agronomist":
        connection = sqlite3.connect("corimaru.db")
        cursor = connection.cursor()
        cursor.execute("SELECT id, farmer_name, growth_stage, rainfall_mm, soil_ph, fertilizer_recommended, water_level FROM recommendations ORDER BY id DESC")
        records = cursor.fetchall()
        cursor.execute("SELECT id, recommendation_id, farmer_name, outcome_rating, comments FROM feedback ORDER BY id DESC")
        feedback = cursor.fetchall()
        connection.close()
        return render_template_string(AGRONOMIST_DASHBOARD, navbar_html=nav, records=records, feedback=feedback)
    elif role == "cooperative_management":
        connection = sqlite3.connect("corimaru.db")
        cursor = connection.cursor()
        cursor.execute("SELECT id, farmer_name, growth_stage, rainfall_mm, soil_ph, fertilizer_recommended, water_level FROM recommendations ORDER BY id DESC")
        records = cursor.fetchall()
        cursor.execute("SELECT id, recommendation_id, farmer_name, outcome_rating, comments FROM feedback ORDER BY id DESC")
        feedback = cursor.fetchall()
        connection.close()
        return render_template_string(MANAGEMENT_DASHBOARD, navbar_html=nav, records=records, feedback=feedback)
    elif role == "system_admin":
        connection = sqlite3.connect("corimaru.db")
        cursor = connection.cursor()
        cursor.execute("SELECT id, username, role FROM users ORDER BY id")
        users = cursor.fetchall()
        cursor.execute("SELECT district, soil_type, average_ph, fertility_status FROM soil_data ORDER BY district")
        soil_data = cursor.fetchall()
        cursor.execute("SELECT id, soil_ph, soil_moisture, recorded_at FROM sensor_readings ORDER BY id DESC LIMIT 20")
        sensor_readings = cursor.fetchall()
        connection.close()
        return render_template_string(ADMIN_DASHBOARD, navbar_html=nav, users=users, soil_data=soil_data, sensor_readings=sensor_readings)
    else:
        return "Unknown role."


@app.route("/diagnose", methods=["GET"])
def diagnose_start():
    if "username" not in session or session["role"] != "farmer":
        return redirect(url_for("login"))
    nav = navbar(session["username"], session["role"])
    return render_template_string(DIAGNOSE_START_PAGE, navbar_html=nav)


@app.route("/diagnose/checklist", methods=["GET"])
def diagnose_checklist():
    if "username" not in session or session["role"] != "farmer":
        return redirect(url_for("login"))
    farmer_name = request.args.get("farmer_name", "")
    stage = request.args.get("stage", "vegetative")
    season = request.args.get("season", "A")
    criteria = get_criteria_for_stage(stage)
    nav = navbar(session["username"], session["role"])
    return render_template_string(
        DIAGNOSE_CHECKLIST_PAGE, navbar_html=nav,
        farmer_name=farmer_name, stage=stage, season=season, criteria=criteria
    )


@app.route("/diagnose/submit", methods=["POST"])
def diagnose_submit():
    if "username" not in session or session["role"] != "farmer":
        return redirect(url_for("login"))
    farmer_name = request.form.get("farmer_name", "")
    stage = request.form.get("stage", "vegetative")
    season = request.form.get("season", "A")
    criteria_ids = [int(cid) for cid in request.form.getlist("criteria_ids")]

    result = diagnose(stage, criteria_ids, season=season)

    nav = navbar(session["username"], session["role"])
    return render_template_string(
        DIAGNOSE_RESULT_PAGE, navbar_html=nav,
        farmer_name=farmer_name, stage=stage, season=result.get("season"),
        status=result.get("status"),
        message=result.get("message"),
        recommendations=result.get("recommendations", [])
    )

@app.route("/recommend", methods=["POST"])
def recommend():
    if "username" not in session or session["role"] != "farmer":
        return redirect(url_for("login"))

    farmer_name = request.form["farmer_name"]
    growth_stage = request.form["growth_stage"]
    water_level = request.form["water_level"]
    season = request.form.get("season", "A")

    clicked_lat = float(request.form.get("clicked_lat", MWOGO_LAT))
    clicked_lng = float(request.form.get("clicked_lng", MWOGO_LON))
    is_bugesera = request.form.get("is_bugesera", "yes") == "yes"

    weather = get_weather_data(clicked_lat, clicked_lng)

    if is_bugesera:
        soil = get_soil_info_bugesera()
        location_label = "Bugesera District (CORIMARU)"
    else:
        soil = get_soil_info_generic()
        location_label = f"Custom location ({clicked_lat:.4f}, {clicked_lng:.4f})"

    rainfall = weather["total_rainfall"]
    soil_ph = soil["ph"]
    stage_code = stage_map[growth_stage]
    water_level_code = water_level_map[water_level]

    input_data = pd.DataFrame(
        [[stage_code, rainfall, soil_ph, water_level_code]],
        columns=["growth_stage_code", "rainfall_mm", "soil_ph", "water_level_code"]
    )
    prediction = model.predict(input_data)
    fertilizer = prediction[0]

    importance = get_feature_importance()
    importance_labels = [item["label"] for item in importance]
    importance_values = [item["percent"] for item in importance]
    top_factor_label = importance[0]["label"]
    top_factor_percent = importance[0]["percent"]

    connection = sqlite3.connect("corimaru.db")
    cursor = connection.cursor()
    cursor.execute("""
      INSERT INTO recommendations (farmer_name, growth_stage, rainfall_mm, soil_ph, fertilizer_recommended, water_level, season)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (farmer_name, growth_stage, rainfall, soil_ph, fertilizer, water_level, season))
    connection.commit()
    new_recommendation_id = cursor.lastrowid
    connection.close()

    nav = navbar(session["username"], session["role"])
    return render_template_string(
        RESULT_PAGE, navbar_html=nav, farmer_name=farmer_name, growth_stage=growth_stage,
        water_level=water_level, season=season, location_label=location_label,
        rainfall=rainfall, soil_ph=soil_ph, soil_type=soil["soil_type"],
        fertility_status=soil["fertility_status"], latest_temp=weather["latest_temp"],
        daily_labels=weather["daily_labels"], daily_values=weather["daily_values"],
        fertilizer=fertilizer, recommendation_id=new_recommendation_id,
        importance_labels=importance_labels, importance_values=importance_values,
        top_factor_label=top_factor_label, top_factor_percent=top_factor_percent,
        soil_source=soil["source"], soil_recorded_at=soil["recorded_at"], soil_moisture=soil["moisture"]
    )


@app.route("/feedback", methods=["POST"])
def feedback():
    if "username" not in session or session["role"] != "farmer":
        return redirect(url_for("login"))
    recommendation_id = request.form["recommendation_id"]
    farmer_name = request.form["farmer_name"]
    outcome_rating = int(request.form["outcome_rating"])
    comments = request.form["comments"]
    connection = sqlite3.connect("corimaru.db")
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO feedback (recommendation_id, farmer_name, outcome_rating, comments)
        VALUES (?, ?, ?, ?)
    """, (recommendation_id, farmer_name, outcome_rating, comments))
    connection.commit()
    connection.close()
    nav = navbar(session["username"], session["role"])
    return render_template_string(FEEDBACK_THANKS_PAGE, navbar_html=nav, farmer_name=farmer_name)


@app.route("/api/sensor-data", methods=["POST"])
def receive_soil_update():
    """Endpoint that receives soil information updates.
    No login required, since an external update source cannot log in through a browser."""
    data = request.get_json(force=True)
    soil_ph = data.get("soil_ph")
    soil_moisture = data.get("soil_moisture")
    recorded_at = data.get("recorded_at")

    if soil_ph is None:
        return jsonify({"error": "soil_ph is required"}), 400

    connection = sqlite3.connect("corimaru.db")
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO sensor_readings (soil_ph, soil_moisture, recorded_at)
        VALUES (?, ?, ?)
    """, (soil_ph, soil_moisture, recorded_at))
    connection.commit()
    connection.close()

    return jsonify({"status": "ok", "message": "Update recorded"}), 201


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)