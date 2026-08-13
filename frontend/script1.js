/* =========================================================
   VARCHAS JAVASCRIPT CONTROLLER
   Unified Agriculture Intelligence Platform
========================================================= */

// Central API Configuration
const API_BASE_URL = "http://127.0.0.1:8000";

// Application State
let currentFarmer = null;
let authToken = localStorage.getItem("varchasToken") || null;

/* =========================================================
   INITIALIZATION
========================================================= */

document.addEventListener("DOMContentLoaded", function () {
    loadSavedFarmer();
});

async function loadSavedFarmer() {
    authToken = localStorage.getItem("varchasToken");
    const savedUser = localStorage.getItem("varchasUser");

    if (savedUser) {
        try {
            currentFarmer = JSON.parse(savedUser);
        } catch (e) {
            currentFarmer = null;
        }
    }

    if (authToken) {
        try {
            // Verify and refresh profile from backend
            const response = await fetch(`${API_BASE_URL}/auth/profile`, {
                headers: {
                    "Authorization": `Bearer ${authToken}`
                }
            });

            if (response.ok) {
                const freshUser = await response.json();
                currentFarmer = {
                    name: freshUser.name,
                    mobile: freshUser.mobile,
                    email: freshUser.email,
                    farmSize: freshUser.farm_size,
                    farmUnit: freshUser.farm_unit,
                    location: freshUser.location
                };
                localStorage.setItem("varchasUser", JSON.stringify(currentFarmer));
                showDashboard();
                return;
            } else {
                // Token expired
                localStorage.removeItem("varchasToken");
                authToken = null;
            }
        } catch (err) {
            console.warn("Backend server offline, using cached credentials if present.");
            if (currentFarmer) {
                showDashboard();
                return;
            }
        }
    }

    showLoginPage();
}

/* =========================================================
   PAGE VISIBILITY
========================================================= */

function showLoginPage() {
    document.getElementById("loginPage").style.display = "flex";
    document.getElementById("dashboard").classList.remove("show");
}

function showDashboard() {
    document.getElementById("loginPage").style.display = "none";
    document.getElementById("dashboard").classList.add("show");

    updateFarmerUI();
    showDashboardPageById("overview");

    // Load initial background telemetry
    if (currentFarmer && currentFarmer.location) {
        loadWeather();
        prepareMarketPage();
    }
}

/* =========================================================
   MODAL CONTROLLERS
========================================================= */

function openLoginForm() {
    const notice = document.getElementById("loginNotice");
    clearNotice(notice);
    document.getElementById("loginModal").classList.add("show");
}

function openRegisterForm() {
    const notice = document.getElementById("registerNotice");
    clearNotice(notice);
    document.getElementById("registerModal").classList.add("show");
}

function openAIChat() {
    document.getElementById("aiChatModal").classList.add("show");
    updateAIWelcome();
}

function closeModal(id) {
    const el = document.getElementById(id);
    if (el) el.classList.remove("show");
}

function switchToRegister() {
    closeModal("loginModal");
    openRegisterForm();
}

/* =========================================================
   NOTICES
========================================================= */

function showNotice(element, message, type) {
    if (!element) return;
    element.innerText = message;
    element.className = "form-notice show " + type;
}

function clearNotice(element) {
    if (!element) return;
    element.innerText = "";
    element.className = "form-notice";
}

/* =========================================================
   AUTHENTICATION: REGISTER & LOGIN
========================================================= */

async function registerUser() {
    const name = document.getElementById("registerName").value.trim();
    const mobile = document.getElementById("registerMobile").value.trim();
    const email = document.getElementById("registerEmail").value.trim().toLowerCase();
    const password = document.getElementById("registerPassword").value;
    const farmSize = parseFloat(document.getElementById("registerFarmSize").value);
    const farmUnit = document.getElementById("registerFarmUnit").value;
    const location = document.getElementById("registerLocation").value.trim();
    const notice = document.getElementById("registerNotice");

    // Client-side validation
    if (!name) return showNotice(notice, "Please enter your full name.", "error");
    if (!mobile || mobile.length < 10) return showNotice(notice, "Please enter a valid 10-digit mobile number.", "error");
    if (!email || !email.includes("@")) return showNotice(notice, "Please enter a valid email address.", "error");
    if (!password || password.length < 4) return showNotice(notice, "Password must be at least 4 characters.", "error");
    if (!farmSize || farmSize <= 0 || isNaN(farmSize)) return showNotice(notice, "Please enter a valid farm size.", "error");
    if (!location) return showNotice(notice, "Please enter your farm location.", "error");

    showNotice(notice, "Creating your Varchas profile...", "success");

    const payload = {
        name: name,
        mobile: mobile,
        email: email,
        password: password,
        farm_size: farmSize,
        farm_unit: farmUnit,
        location: location
    };

    try {
        const response = await fetch(`${API_BASE_URL}/auth/register`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (!response.ok) {
            const errorMsg = data.detail || "Registration failed. Please check your inputs.";
            showNotice(notice, typeof errorMsg === "string" ? errorMsg : "Validation error on server.", "error");
            return;
        }

        // Success
        authToken = data.access_token;
        localStorage.setItem("varchasToken", authToken);
        currentFarmer = {
            name: data.user.name,
            mobile: data.user.mobile,
            email: data.user.email,
            farmSize: data.user.farm_size,
            farmUnit: data.user.farm_unit,
            location: data.user.location
        };
        localStorage.setItem("varchasUser", JSON.stringify(currentFarmer));

        showNotice(notice, "Account created successfully! Loading your dashboard...", "success");
        setTimeout(() => {
            closeModal("registerModal");
            showDashboard();
        }, 600);

    } catch (err) {
        showNotice(notice, "Unable to connect to backend server. Make sure FastAPI is running on port 8000.", "error");
    }
}

async function loginUser() {
    const identifier = document.getElementById("loginIdentifier").value.trim();
    const password = document.getElementById("loginPassword").value;
    const notice = document.getElementById("loginNotice");

    if (!identifier) return showNotice(notice, "Please enter your email or mobile number.", "error");
    if (!password) return showNotice(notice, "Please enter your password.", "error");

    showNotice(notice, "Logging in...", "success");

    try {
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ identifier: identifier, password: password })
        });

        const data = await response.json();

        if (!response.ok) {
            const errorMsg = data.detail || "Invalid login credentials.";
            showNotice(notice, errorMsg, "error");
            return;
        }

        // Success
        authToken = data.access_token;
        localStorage.setItem("varchasToken", authToken);
        currentFarmer = {
            name: data.user.name,
            mobile: data.user.mobile,
            email: data.user.email,
            farmSize: data.user.farm_size,
            farmUnit: data.user.farm_unit,
            location: data.user.location
        };
        localStorage.setItem("varchasUser", JSON.stringify(currentFarmer));

        showNotice(notice, "Login successful!", "success");
        setTimeout(() => {
            closeModal("loginModal");
            showDashboard();
        }, 500);

    } catch (err) {
        showNotice(notice, "Cannot connect to server. Ensure FastAPI backend is running on port 8000.", "error");
    }
}

function logoutUser() {
    localStorage.removeItem("varchasToken");
    localStorage.removeItem("varchasUser");
    authToken = null;
    currentFarmer = null;
    showLoginPage();
}

/* =========================================================
   UI & PROFILE UPDATES
========================================================= */

function isFarmerProfileComplete(user) {
    return Boolean(user && user.name && user.location && user.farmSize);
}

function updateFarmerUI() {
    if (!currentFarmer) return;

    const initial = currentFarmer.name ? currentFarmer.name.charAt(0).toUpperCase() : "F";
    const displayName = currentFarmer.name || "Farmer";
    const loc = currentFarmer.location || "Location Not Set";
    const sizeStr = `${currentFarmer.farmSize || 1} ${currentFarmer.farmUnit || "acres"}`;

    // Header & Welcome
    document.getElementById("userName").innerText = displayName;
    document.getElementById("userLocation").innerText = loc;
    document.getElementById("profileAvatar").innerText = initial;
    document.getElementById("pageTitle").innerText = `Good Morning, ${displayName} 👋`;
    document.getElementById("welcomeName").innerHTML = `From Guesswork<br>to Growth 🌱`;

    // Overview Summary
    document.getElementById("summaryName").innerText = displayName;
    document.getElementById("summaryLocation").innerText = loc;
    document.getElementById("summaryFarmSize").innerText = sizeStr;

    // Profile Page Sync
    document.getElementById("profileName").value = currentFarmer.name || "";
    document.getElementById("profileMobile").value = currentFarmer.mobile || "";
    document.getElementById("profileEmail").value = currentFarmer.email || "";
    document.getElementById("profileFarmSize").value = currentFarmer.farmSize || 1.0;
    document.getElementById("profileFarmUnit").value = currentFarmer.farmUnit || "acres";
    document.getElementById("profileLocation").value = currentFarmer.location || "";
    document.getElementById("profilePageName").innerText = displayName;
    document.getElementById("profilePageAvatar").innerText = initial;
}

function openProfilePage() {
    showDashboardPageById("profile");
}

async function saveProfileChanges() {
    const name = document.getElementById("profileName").value.trim();
    const mobile = document.getElementById("profileMobile").value.trim();
    const email = document.getElementById("profileEmail").value.trim().toLowerCase();
    const farmSize = parseFloat(document.getElementById("profileFarmSize").value);
    const farmUnit = document.getElementById("profileFarmUnit").value;
    const location = document.getElementById("profileLocation").value.trim();
    const notice = document.getElementById("profileEditNotice");

    if (!name || !mobile || !email || !farmSize || !location) {
        showNotice(notice, "Please fill out all fields.", "error");
        return;
    }

    const payload = {
        name: name,
        mobile: mobile,
        email: email,
        farm_size: farmSize,
        farm_unit: farmUnit,
        location: location
    };

    try {
        const response = await fetch(`${API_BASE_URL}/auth/profile`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${authToken}`
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();
        if (!response.ok) {
            showNotice(notice, data.detail || "Failed to update profile.", "error");
            return;
        }

        currentFarmer = {
            name: data.name,
            mobile: data.mobile,
            email: data.email,
            farmSize: data.farm_size,
            farmUnit: data.farm_unit,
            location: data.location
        };
        localStorage.setItem("varchasUser", JSON.stringify(currentFarmer));

        showNotice(notice, "Profile updated successfully! Refreshing telemetry...", "success");
        updateFarmerUI();

        // Refresh weather and market
        loadWeather();
        prepareMarketPage();
        if (document.getElementById("schemes").classList.contains("active-page")) {
            loadSchemesPage();
        }

        setTimeout(() => clearNotice(notice), 3000);
    } catch (err) {
        showNotice(notice, "Error connecting to server.", "error");
    }
}

/* =========================================================
   NAVIGATION & TABS
========================================================= */

function showDashboardPage(pageId, buttonElement) {
    // Switch active page
    const pages = document.querySelectorAll(".dashboard-page");
    pages.forEach(p => p.classList.remove("active-page"));

    const target = document.getElementById(pageId);
    if (target) {
        target.classList.add("active-page");
    }

    // Switch active nav item
    const navButtons = document.querySelectorAll(".sidebar nav .nav-item");
    navButtons.forEach(b => b.classList.remove("active"));
    if (buttonElement) {
        buttonElement.classList.add("active");
    }

    // Page Specific Preparations
    if (pageId === "weather") {
        loadWeather();
    } else if (pageId === "crop") {
        prepareCropPage();
    } else if (pageId === "market") {
        prepareMarketPage();
    } else if (pageId === "schemes") {
        loadSchemesPage();
    }
}

function showDashboardPageById(pageId) {
    const navBtn = document.getElementById(`nav-${pageId}`);
    showDashboardPage(pageId, navBtn);
}

/* =========================================================
   WEATHER REPORT MODULE
========================================================= */

async function loadWeather() {
    const loading = document.getElementById("weatherLoading");
    const content = document.getElementById("weatherContent");
    const error = document.getElementById("weatherError");
    const locationText = document.getElementById("weatherLocationText");

    const loc = currentFarmer && currentFarmer.location ? currentFarmer.location : "Narsapur, Telangana";
    locationText.innerText = `Weather telemetry for ${loc}`;

    loading.style.display = "block";
    content.style.display = "none";
    error.style.display = "none";

    try {
        const response = await fetch(`${API_BASE_URL}/weather?location=${encodeURIComponent(loc)}`);
        if (!response.ok) throw new Error("Weather fetch failed.");

        const data = await response.json();

        // Populate Weather UI
        document.getElementById("weatherTemperature").innerText = `${data.temperature}°C`;
        document.getElementById("weatherDescription").innerText = data.condition;
        document.getElementById("weatherPlace").innerText = data.location;
        document.getElementById("weatherIcon").innerText = data.icon || "🌤️";
        document.getElementById("weatherHumidity").innerText = `${data.humidity}%`;
        document.getElementById("weatherRain").innerText = `${data.rain} mm`;
        document.getElementById("weatherWind").innerText = `${data.wind_speed} km/h`;
        document.getElementById("weatherFeels").innerText = `${data.feels_like}°C`;
        document.getElementById("weatherAlert").innerText = data.alert;

        // Dashboard overview stats
        document.getElementById("dashboardTemperature").innerText = `${data.temperature}°C • ${data.condition}`;
        document.getElementById("dashboardWeatherStatus").innerText = data.alert.slice(0, 48) + "...";

        loading.style.display = "none";
        content.style.display = "block";

    } catch (err) {
        loading.style.display = "none";
        error.style.display = "block";
        document.getElementById("dashboardWeatherStatus").innerText = "Weather telemetry unavailable";
    }
}

/* =========================================================
   CROP RECOMMENDATION MODULE
========================================================= */

function prepareCropPage() {
    const required = document.getElementById("cropInputRequired");
    const content = document.getElementById("cropContent");

    if (!currentFarmer || !currentFarmer.location) {
        required.style.display = "block";
        content.style.display = "none";
        return;
    }

    required.style.display = "none";
    content.style.display = "block";

    document.getElementById("cropLocation").value = currentFarmer.location;
    document.getElementById("cropFarmSize").value = `${currentFarmer.farmSize} ${currentFarmer.farmUnit}`;
}

async function generateCropRecommendation() {
    const loc = currentFarmer ? currentFarmer.location : document.getElementById("cropLocation").value;
    const farmSize = currentFarmer ? currentFarmer.farmSize : 1.0;
    const season = document.getElementById("cropSeason").value;
    const budget = parseFloat(document.getElementById("cropBudget").value) || 50000;
    const ph = parseFloat(document.getElementById("cropPH").value) || 6.5;
    const nitrogen = parseFloat(document.getElementById("cropNitrogen").value) || 80;
    const phosphorus = parseFloat(document.getElementById("cropPhosphorus").value) || 40;
    const potassium = parseFloat(document.getElementById("cropPotassium").value) || 60;
    const moisture = parseFloat(document.getElementById("cropMoisture").value) || 35;

    const resultBox = document.getElementById("cropRecommendationResult");
    resultBox.innerHTML = `
        <div class="loading-card" style="display:block;">
            <div class="spinner"></div>
            <p>Evaluating multi-factor soil, season, and agronomic criteria on backend...</p>
        </div>
    `;

    const payload = {
        location: loc,
        land_size: farmSize,
        season: season,
        budget: budget,
        ph: ph,
        nitrogen: nitrogen,
        phosphorus: phosphorus,
        potassium: potassium,
        moisture: moisture
    };

    try {
        const headers = { "Content-Type": "application/json" };
        if (authToken) headers["Authorization"] = `Bearer ${authToken}`;

        const response = await fetch(`${API_BASE_URL}/analyze-farm`, {
            method: "POST",
            headers: headers,
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const errData = await response.json();
            throw new Error(errData.detail || "Server error in crop recommendation.");
        }

        const data = await response.json();

        // Update dashboard card
        document.getElementById("dashboardCrop").innerText = data.recommended_crop;
        document.getElementById("dashboardSoil").innerText = `pH ${ph} • Moisture ${moisture}%`;

        // Render result card
        let secondaryTags = (data.secondary_crops || []).map(c => `<span class="crop-tag">${c}</span>`).join(" ");
        let schemesList = (data.applicable_schemes || []).map(s => `
            <div class="scheme-mini-card">
                <div>
                    <strong>${s.name}</strong>
                    <small>${s.benefit}</small>
                </div>
                <a href="${s.url}" target="_blank" rel="noopener noreferrer" class="portal-link-btn">Open Portal &rarr;</a>
            </div>
        `).join("");

        resultBox.innerHTML = `
            <div class="crop-result-card">
                <div class="crop-header-banner">
                    <div>
                        <h2>🌱 VARCHAS AGRONOMIC RECOMMENDATION</h2>
                        <h1>${data.recommended_crop}</h1>
                    </div>
                    <div class="confidence-badge">
                        ${Math.round(data.confidence_score * 100)}% Suitability Score
                    </div>
                </div>

                <div class="crop-reason">
                    <strong>Agronomic Justification:</strong><br>
                    ${data.reason}
                </div>

                <div class="result-specs-grid">
                    <div class="spec-box">
                        <h4>Farm Conditions</h4>
                        <p><strong>Location:</strong> ${data.farm_data.location}</p>
                        <p><strong>Farm Size:</strong> ${data.farm_data.land_size} ${currentFarmer.farmUnit || "acres"}</p>
                        <p><strong>Season:</strong> ${data.farm_data.season}</p>
                        <p><strong>Allocated Budget:</strong> ₹${data.farm_data.budget.toLocaleString()}</p>
                    </div>

                    <div class="spec-box">
                        <h4>Soil Test Telemetry</h4>
                        <p><strong>Soil pH:</strong> ${data.farm_data.ph}</p>
                        <p><strong>Nitrogen (N):</strong> ${data.farm_data.nitrogen} kg/ha</p>
                        <p><strong>Phosphorus (P):</strong> ${data.farm_data.phosphorus} kg/ha</p>
                        <p><strong>Potassium (K):</strong> ${data.farm_data.potassium} kg/ha</p>
                        <p><strong>Moisture:</strong> ${data.farm_data.moisture}%</p>
                    </div>
                </div>

                <div class="spec-box" style="margin-bottom: 20px;">
                    <h4>Viable Secondary Crop Alternatives</h4>
                    <div class="secondary-crops-badge">
                        ${secondaryTags}
                    </div>
                </div>

                <div class="schemes-recommendation-block">
                    <h4>🏛️ Recommended Government Portals for ${data.recommended_crop}:</h4>
                    ${schemesList}
                </div>

                <small class="prototype-disclaimer">
                    * ${data.disclaimer}
                </small>
            </div>
        `;

    } catch (err) {
        resultBox.innerHTML = `
            <div class="alert-card" style="background:var(--danger-light); color:var(--danger); border-color:#f8c6c6;">
                ⚠️ <strong>Recommendation Error:</strong> ${err.message}
            </div>
        `;
    }
}

/* =========================================================
   MARKET ANALYTICS MODULE
========================================================= */

async function prepareMarketPage() {
    const required = document.getElementById("marketInputRequired");
    const content = document.getElementById("marketContent");
    const container = document.getElementById("marketCardsContainer");

    if (!currentFarmer || !currentFarmer.location) {
        required.style.display = "block";
        content.style.display = "none";
        return;
    }

    required.style.display = "none";
    content.style.display = "block";

    const loc = currentFarmer.location;
    const size = currentFarmer.farmSize;
    const unit = currentFarmer.farmUnit;

    document.getElementById("marketLocationText").innerText = `APMC Mandi benchmark analysis for your ${size} ${unit} farm in ${loc}.`;

    try {
        const headers = {};
        if (authToken) headers["Authorization"] = `Bearer ${authToken}`;

        const url = `${API_BASE_URL}/market?location=${encodeURIComponent(loc)}&farm_size=${size}&farm_unit=${unit}`;
        const response = await fetch(url, { headers: headers });
        if (!response.ok) throw new Error("Failed to fetch market data.");

        const data = await response.json();

        // Render Crop Market Cards
        container.innerHTML = (data.crops || []).map(c => `
            <div class="market-card">
                <span>${c.emoji} ${c.crop}</span>
                <strong>₹${c.price_per_quintal.toLocaleString()}</strong>
                <small>Mandi benchmark / quintal</small>
                <div class="${c.is_positive_trend ? 'positive' : 'negative'}">
                    ${c.is_positive_trend ? '▲' : '▼'} ${Math.abs(c.price_trend_percent)}%
                </div>
            </div>
        `).join("");

        // Populate Profit Analysis
        document.getElementById("marketFarmInfo").innerText = `Calculated on backend for ${data.farm_size} ${data.farm_unit} in ${data.location}.`;
        document.getElementById("marketCost").innerText = `₹${data.total_estimated_cost.toLocaleString()}`;
        document.getElementById("marketRevenue").innerText = `₹${data.total_expected_revenue.toLocaleString()}`;
        document.getElementById("marketProfit").innerText = `₹${data.total_estimated_profit.toLocaleString()}`;

        // Dashboard overview profit stat
        document.getElementById("dashboardProfit").innerText = `₹${data.total_estimated_profit.toLocaleString()}`;

    } catch (err) {
        console.error("Market fetch error:", err);
    }
}

/* =========================================================
   PEST & CROP DISEASE DETECTION MODULE (DYNAMIC COMPUTER VISION)
========================================================= */

function previewPestImage() {
    const input = document.getElementById("pestImage");
    const preview = document.getElementById("pestPreview");
    preview.innerHTML = "";

    if (!input.files || !input.files[0]) return;

    const file = input.files[0];
    const reader = new FileReader();
    reader.onload = function (e) {
        preview.innerHTML = `<img src="${e.target.result}" alt="Crop foliage preview">`;
    };
    reader.readAsDataURL(file);
}

async function analyzePest() {
    const input = document.getElementById("pestImage");
    const resultBox = document.getElementById("pestResult");

    if (!input.files || !input.files[0]) {
        resultBox.innerHTML = `
            <div class="alert-card">
                ⚠️ Please select and upload a crop foliage image first.
            </div>
        `;
        return;
    }

    const file = input.files[0];
    const validExtensions = ["jpg", "jpeg", "png", "webp"];
    const fileExt = file.name.split(".").pop().toLowerCase();

    if (!validExtensions.includes(fileExt)) {
        resultBox.innerHTML = `
            <div class="alert-card" style="background:var(--danger-light); color:var(--danger); border-color:#f8c6c6;">
                ⚠️ Unsupported file format (.${fileExt}). Please upload a valid image (.jpg, .jpeg, .png, or .webp).
            </div>
        `;
        return;
    }

    if (file.size > 10 * 1024 * 1024) {
        resultBox.innerHTML = `
            <div class="alert-card" style="background:var(--danger-light); color:var(--danger); border-color:#f8c6c6;">
                ⚠️ Image file exceeds 10MB limit. Please upload a smaller photo.
            </div>
        `;
        return;
    }

    resultBox.innerHTML = `
        <div class="loading-card" style="display:block;">
            <div class="spinner"></div>
            <p>Analyzing crop foliage with Computer Vision pathology model...</p>
            <small style="color:var(--muted); font-size:12px;">Evaluating vegetative spectral indices, lesion patterns, and IPM protocols</small>
        </div>
    `;

    const formData = new FormData();
    formData.append("file", file);

    try {
        const headers = {};
        if (authToken) headers["Authorization"] = `Bearer ${authToken}`;

        const response = await fetch(`${API_BASE_URL}/analyze-pest`, {
            method: "POST",
            headers: headers,
            body: formData
        });

        if (!response.ok) {
            const errData = await response.json().catch(() => ({}));
            throw new Error(errData.detail || "Server returned an error during image diagnosis.");
        }

        const data = await response.json();

        if (data.success === false) {
            resultBox.innerHTML = `
                <div class="alert-card" style="background:var(--danger-light); color:var(--danger); border-color:#f8c6c6;">
                    ⚠️ ${data.error || "Pest detection service temporarily unavailable. Please try again."}
                </div>
            `;
            return;
        }

        // Evaluate Confidence Levels
        const confPercent = Math.round((data.confidence || 0) * 100);
        let confLevel = "High Confidence";
        let confBadgeClass = "conf-high";

        if (confPercent < 60) {
            confLevel = "Low Confidence / Uncertain";
            confBadgeClass = "conf-low";
        } else if (confPercent < 80) {
            confLevel = "Moderate Confidence";
            confBadgeClass = "conf-moderate";
        }

        // Build HTML sections from dynamic response
        const symptomsHtml = (data.symptoms && data.symptoms.length > 0)
            ? `<div class="pest-block">
                 <h4>🔍 Observable Symptoms</h4>
                 <ul class="pest-info-list">${data.symptoms.map(s => `<li>${s}</li>`).join("")}</ul>
               </div>`
            : "";

        const recommendationsHtml = (data.recommendation && data.recommendation.length > 0)
            ? `<div class="pest-block">
                 <h4>✅ Recommended Actions & Treatments</h4>
                 <ul class="pest-info-list">${data.recommendation.map(r => `<li>${r}</li>`).join("")}</ul>
               </div>`
            : "";

        const preventionHtml = (data.prevention && data.prevention.length > 0)
            ? `<div class="pest-block">
                 <h4>🛡️ Prevention & Integrated Pest Management (IPM)</h4>
                 <ul class="pest-info-list">${data.prevention.map(p => `<li>${p}</li>`).join("")}</ul>
               </div>`
            : "";

        resultBox.innerHTML = `
            <div class="pest-result-card">
                <div class="pest-header-flex">
                    <div>
                        <h3>🐛 Computer Vision Pathology Result</h3>
                        <h2>${data.diagnosis}</h2>
                    </div>
                    <div class="severity-badge severity-${data.severity || 'Unknown'}">
                        ${data.severity || 'Unknown'} Severity
                    </div>
                </div>

                <div class="pest-meta-grid">
                    <div class="meta-item">
                        <span>Affected Crop</span>
                        <strong>${data.crop || 'Unknown'}</strong>
                    </div>
                    <div class="meta-item">
                        <span>Pathology Category</span>
                        <strong>${data.pest_type || 'Unknown'}</strong>
                    </div>
                    <div class="meta-item">
                        <span>Detection Confidence</span>
                        <strong class="${confBadgeClass}">${confPercent}% (${confLevel})</strong>
                    </div>
                </div>

                <div class="confidence-bar-wrapper">
                    <div class="confidence-bar-fill ${confBadgeClass}" style="width: ${Math.max(confPercent, 5)}%;"></div>
                </div>

                ${symptomsHtml}
                ${recommendationsHtml}
                ${preventionHtml}

                <div class="pest-footer-block">
                    <div class="source-tag">
                        📚 <strong>Knowledge Source:</strong> ${data.source || 'FAO / ICAR Plant Protection Protocols'}
                    </div>
                    <div class="warning-tag">
                        ⚠️ <strong>Warning Note:</strong> ${data.warning || 'AI-assisted identification. Confirm uncertain cases with a qualified agricultural expert.'}
                    </div>
                </div>
            </div>
        `;

    } catch (err) {
        resultBox.innerHTML = `
            <div class="alert-card" style="background:var(--danger-light); color:var(--danger); border-color:#f8c6c6;">
                ⚠️ <strong>Varchas could not complete image analysis:</strong> ${err.message || 'Please check server connection and try again.'}
            </div>
        `;
    }
}

/* =========================================================
   GOVERNMENT SCHEMES MODULE
========================================================= */

async function loadSchemesPage() {
    const container = document.getElementById("schemesContainer");
    container.innerHTML = `
        <div class="loading-card" style="display:block; grid-column:1/-1;">
            <div class="spinner"></div>
            <p>Matching applicable Central & State government agricultural schemes...</p>
        </div>
    `;

    const size = currentFarmer ? currentFarmer.farmSize : 1.0;
    const unit = currentFarmer ? currentFarmer.farmUnit : "acres";
    const loc = currentFarmer ? currentFarmer.location : "Telangana, India";

    try {
        const headers = {};
        if (authToken) headers["Authorization"] = `Bearer ${authToken}`;

        const url = `${API_BASE_URL}/schemes?farm_size=${size}&farm_unit=${unit}&location=${encodeURIComponent(loc)}`;
        const response = await fetch(url, { headers: headers });
        if (!response.ok) throw new Error("Schemes fetch failed.");

        const data = await response.json();

        container.innerHTML = (data.schemes || []).map(s => `
            <div class="scheme-card">
                <div>
                    <span class="scheme-badge">${s.category}</span>
                    <h3>${s.name} (${s.short_name})</h3>
                    <p class="scheme-benefit">💰 ${s.benefit}</p>
                    <p class="scheme-desc">${s.description}</p>
                </div>
                <div class="scheme-actions">
                    <span class="scheme-match-note">✓ ${s.match_reason}</span>
                    <a href="${s.portal_url}" target="_blank" rel="noopener noreferrer" class="portal-action-btn">
                        Open ${s.portal_name} &rarr;
                    </a>
                </div>
            </div>
        `).join("");

    } catch (err) {
        container.innerHTML = `
            <div class="alert-card" style="grid-column:1/-1;">
                ⚠️ Could not load government schemes from backend. Please verify server connection.
            </div>
        `;
    }
}

/* =========================================================
   VARCHAS AI ASSISTANT CHAT
========================================================= */

function updateAIWelcome() {
    // Welcome status is handled in chat container
}

function handleChatKey(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
}

function askQuickPrompt(promptText) {
    document.getElementById("chatInput").value = promptText;
    sendMessage();
}

async function sendMessage() {
    const input = document.getElementById("chatInput");
    const message = input.value.trim();
    if (!message) return;

    const chatContainer = document.getElementById("chatMessages");

    // Add User Bubble
    const userDiv = document.createElement("div");
    userDiv.className = "user-message";
    userDiv.innerText = message;
    chatContainer.appendChild(userDiv);

    input.value = "";

    // Add Thinking Bubble
    const thinkingDiv = document.createElement("div");
    thinkingDiv.className = "ai-message";
    thinkingDiv.innerHTML = "<em>🤖 Varchas AI is thinking...</em>";
    chatContainer.appendChild(thinkingDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;

    const farmContext = currentFarmer ? {
        name: currentFarmer.name,
        location: currentFarmer.location,
        farm_size: currentFarmer.farmSize,
        farm_unit: currentFarmer.farmUnit
    } : null;

    try {
        const headers = { "Content-Type": "application/json" };
        if (authToken) headers["Authorization"] = `Bearer ${authToken}`;

        const response = await fetch(`${API_BASE_URL}/chat`, {
            method: "POST",
            headers: headers,
            body: JSON.stringify({
                message: message,
                farm_context: farmContext
            })
        });

        const data = await response.json();
        thinkingDiv.remove();

        const aiDiv = document.createElement("div");
        aiDiv.className = "ai-message";

        // Convert simple markdown formatting (bold, newlines) to HTML safely
        let formatted = (data.answer || "")
            .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
            .replace(/\*(.*?)\*/g, "<em>$1</em>")
            .replace(/\[(.*?)\]\((.*?)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>')
            .replace(/\n/g, "<br>");

        aiDiv.innerHTML = formatted;

        // Add suggested action chips if returned
        if (data.suggested_actions && data.suggested_actions.length > 0) {
            const chipsDiv = document.createElement("div");
            chipsDiv.className = "quick-chips-wrapper";
            data.suggested_actions.forEach(action => {
                const btn = document.createElement("button");
                btn.className = "quick-chip";
                btn.innerText = action;
                btn.onclick = () => askQuickPrompt(action);
                chipsDiv.appendChild(btn);
            });
            aiDiv.appendChild(chipsDiv);
        }

        chatContainer.appendChild(aiDiv);
        chatContainer.scrollTop = chatContainer.scrollHeight;

    } catch (err) {
        thinkingDiv.innerHTML = "⚠️ Sorry, I could not connect to the Varchas AI backend server. Please verify FastAPI is running.";
    }
}

/* =========================================================
   UTILITIES
========================================================= */

function formatCurrency(value) {
    return "₹" + Math.round(value).toLocaleString();
}