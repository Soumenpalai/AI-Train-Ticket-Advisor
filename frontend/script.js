"use strict";

/* =========================================================
   RAILAI FRONTEND
   Train Search + Station Search + AI Recommendation
   ========================================================= */

const API_BASE = "http://127.0.0.1:5000/api/trains";
const AI_API = "http://127.0.0.1:5000/api/ai";

console.log("🚆 RailAI script loaded");


/* =========================================================
   DOM READY
   ========================================================= */

document.addEventListener("DOMContentLoaded", function () {

    console.log("✅ DOM READY");


    /* -----------------------------------------------------
       NORMAL TRAIN SEARCH
    ----------------------------------------------------- */

    bindStationSearch(
        "sourceSearch",
        "source",
        "sourceSuggestions"
    );


    bindStationSearch(
        "destinationSearch",
        "destination",
        "destinationSuggestions"
    );


    /* -----------------------------------------------------
       AI STATION SEARCH
    ----------------------------------------------------- */

    bindStationSearch(
        "aiSourceSearch",
        "aiSource",
        "aiSourceSuggestions"
    );


    bindStationSearch(
        "aiDestinationSearch",
        "aiDestination",
        "aiDestinationSuggestions"
    );


    /* -----------------------------------------------------
       NORMAL SEARCH BUTTON
    ----------------------------------------------------- */

    const searchBtn =
        document.getElementById("searchBtn");


    if (searchBtn) {

        searchBtn.addEventListener(
            "click",
            searchTrains
        );

        console.log(
            "✅ Train Search button connected"
        );
    }


    /* -----------------------------------------------------
       AI BUTTON
    ----------------------------------------------------- */

    const aiBtn =
        document.getElementById("aiBtn");


    if (aiBtn) {

        aiBtn.addEventListener(
            "click",
            getAIRecommendation
        );

        console.log(
            "✅ AI button connected"
        );
    }


    /* -----------------------------------------------------
       DATE
    ----------------------------------------------------- */

    setMinimumDate();


    /* -----------------------------------------------------
       CLOSE SUGGESTIONS
    ----------------------------------------------------- */

    document.addEventListener(
        "click",
        function (event) {

            if (
                !event.target.closest(".field")
            ) {

                hideAllSuggestions();

            }

        }
    );


    /* -----------------------------------------------------
       SWAP BUTTON
    ----------------------------------------------------- */

    const swapButton =
        document.querySelector(".swap");


    if (swapButton) {

        swapButton.addEventListener(
            "click",
            swapStations
        );

    }

});


/* =========================================================
   MINIMUM DATE
   ========================================================= */

function setMinimumDate() {

    const dateInput =
        document.getElementById("journeyDate");


    if (!dateInput) {

        return;

    }


    const today =
        new Date();


    const year =
        today.getFullYear();


    const month =
        String(
            today.getMonth() + 1
        ).padStart(2, "0");


    const day =
        String(
            today.getDate()
        ).padStart(2, "0");


    dateInput.min =
        `${year}-${month}-${day}`;

}


/* =========================================================
   STATION SEARCH
   ========================================================= */

function bindStationSearch(
    inputId,
    hiddenId,
    boxId
) {

    const input =
        document.getElementById(inputId);


    const hidden =
        document.getElementById(hiddenId);


    const box =
        document.getElementById(boxId);


    if (
        !input ||
        !hidden ||
        !box
    ) {

        console.error(
            "❌ Missing station elements:",
            {
                inputId,
                hiddenId,
                boxId
            }
        );

        return;

    }


    console.log(
        "✅ Station search connected:",
        inputId
    );


    let timer = null;


    input.addEventListener(
        "input",
        function () {

            const query =
                input.value.trim();


            /* ------------------------------------------------
               USER CHANGED TEXT
            ------------------------------------------------ */

            hidden.value = "";


            clearTimeout(timer);


            if (!query) {

                box.innerHTML = "";

                box.style.display =
                    "none";

                return;

            }


            /* ------------------------------------------------
               SEARCHING
            ------------------------------------------------ */

            box.style.display =
                "block";


            box.innerHTML = `
                <div class="station-option">
                    ⏳ Searching stations...
                </div>
            `;


            timer =
                setTimeout(
                    async function () {

                        await searchStations(
                            query,
                            input,
                            hidden,
                            box
                        );

                    },
                    250
                );

        }
    );


    /* -----------------------------------------------------
       KEYBOARD NAVIGATION
    ----------------------------------------------------- */

    input.addEventListener(
        "keydown",
        function (event) {

            if (
                event.key === "Escape"
            ) {

                box.style.display =
                    "none";

            }

        }
    );

}


/* =========================================================
   CALL STATION API
   ========================================================= */

async function searchStations(
    query,
    input,
    hidden,
    box
) {

    try {

        const url =
            API_BASE +
            "/stations?q=" +
            encodeURIComponent(query);


        console.log(
            "🔎 Station request:",
            url
        );


        const response =
            await fetch(url);


        console.log(
            "📡 Station status:",
            response.status
        );


        if (!response.ok) {

            throw new Error(
                "Station API HTTP " +
                response.status
            );

        }


        const data =
            await response.json();


        console.log(
            "📦 Station response:",
            data
        );


        if (
            !data ||
            !Array.isArray(
                data.stations
            )
        ) {

            throw new Error(
                "Invalid station response"
            );

        }


        if (
            data.stations.length === 0
        ) {

            box.innerHTML = `
                <div class="station-option">
                    ❌ No station found
                </div>
            `;

            box.style.display =
                "block";

            return;

        }


        renderStations(
            data.stations,
            input,
            hidden,
            box
        );


    } catch (error) {

        console.error(
            "❌ Station API error:",
            error
        );


        box.innerHTML = `
            <div class="station-option">
                ❌ Station API error
            </div>
        `;


        box.style.display =
            "block";

    }

}


/* =========================================================
   RENDER STATIONS
   ========================================================= */

function renderStations(
    stations,
    input,
    hidden,
    box
) {

    box.innerHTML = "";


    stations.forEach(
        function (station) {

            const code =
                String(
                    station.code || ""
                ).trim();


            const name =
                String(
                    station.name || ""
                ).trim();


            const state =
                String(
                    station.state || ""
                ).trim();


            const item =
                document.createElement(
                    "div"
                );


            item.className =
                "station-option";


            item.innerHTML = `
                <div class="station-name">
                    ${escapeHTML(name)}
                </div>

                <div class="station-meta">
                    ${escapeHTML(code)}
                    ${
                        state
                            ? " · " +
                              escapeHTML(state)
                            : ""
                    }
                </div>
            `;


            item.addEventListener(
                "click",
                function () {

                    input.value =
                        name;


                    hidden.value =
                        code;


                    console.log(
                        "✅ Station selected:",
                        {
                            code: code,
                            name: name
                        }
                    );


                    box.innerHTML =
                        "";


                    box.style.display =
                        "none";

                }
            );


            box.appendChild(item);

        }
    );


    box.style.display =
        "block";

}


/* =========================================================
   ESCAPE HTML
   ========================================================= */

function escapeHTML(value) {

    return String(value)

        .replace(
            /&/g,
            "&amp;"
        )

        .replace(
            /</g,
            "&lt;"
        )

        .replace(
            />/g,
            "&gt;"
        )

        .replace(
            /"/g,
            "&quot;"
        )

        .replace(
            /'/g,
            "&#039;"
        );

}


/* =========================================================
   HIDE ALL SUGGESTIONS
   ========================================================= */

function hideAllSuggestions() {

    const boxes =
        document.querySelectorAll(
            ".suggestions"
        );


    boxes.forEach(
        function (box) {

            box.style.display =
                "none";

        }
    );

}


/* =========================================================
   NORMAL TRAIN SEARCH
   ========================================================= */

async function searchTrains() {

    const source =
        getValue("source");


    const destination =
        getValue("destination");


    const sourceText =
        getValue("sourceSearch");


    const destinationText =
        getValue(
            "destinationSearch"
        );


    const journeyDate =
        getValue(
            "journeyDate"
        );


    const classType =
        getValue(
            "classType"
        );


    const quota =
        getValue(
            "quota"
        );


    const message =
        document.getElementById(
            "searchMessage"
        );


    const results =
        document.getElementById(
            "trainResults"
        );


    /* -----------------------------------------------------
       CLEAR
    ----------------------------------------------------- */

    if (message) {

        message.innerHTML =
            "";

    }


    if (results) {

        results.innerHTML =
            "";

    }


    /* -----------------------------------------------------
       VALIDATION
    ----------------------------------------------------- */

    if (!source) {

        showMessage(
            message,
            "❌ Please select a FROM station."
        );

        return;

    }


    if (!destination) {

        showMessage(
            message,
            "❌ Please select a TO station."
        );

        return;

    }


    if (
        source.toUpperCase() ===
        destination.toUpperCase()
    ) {

        showMessage(
            message,
            "❌ FROM and TO stations cannot be same."
        );

        return;

    }


    console.log(
        "🚆 TRAIN SEARCH",
        {
            source,
            destination,
            sourceText,
            destinationText,
            journeyDate,
            classType,
            quota
        }
    );


    /* -----------------------------------------------------
       LOADING
    ----------------------------------------------------- */

    showMessage(
        message,
        "⏳ Searching trains..."
    );


    try {

        let url =
            API_BASE +
            "/search?from=" +
            encodeURIComponent(
                source
            ) +
            "&to=" +
            encodeURIComponent(
                destination
            );


        console.log(
            "🔎 Train API:",
            url
        );


        const response =
            await fetch(url);


        console.log(
            "📡 Train status:",
            response.status
        );


        if (!response.ok) {

            throw new Error(
                "Train API HTTP " +
                response.status
            );

        }


        const data =
            await response.json();


        console.log(
            "📦 Train response:",
            data
        );


        if (
            !data ||
            !Array.isArray(
                data.trains
            )
        ) {

            throw new Error(
                "Invalid train response"
            );

        }


        if (
            data.trains.length === 0
        ) {

            showMessage(
                message,
                `
                <div class="no-trains">
                    <h3>🚆 No trains found</h3>
                    <p>
                        No direct train was found for
                        <strong>${escapeHTML(source)}</strong>
                        →
                        <strong>${escapeHTML(destination)}</strong>.
                    </p>
                </div>
                `
            );

            return;

        }


        /* ------------------------------------------------
           CLASS FILTER
        ------------------------------------------------ */

        let trains =
            data.trains;


        if (classType) {

            const filtered =
                trains.filter(
                    function (train) {

                        return String(
                            train.class_type ||
                            ""
                        ).toLowerCase()
                        ===
                        classType.toLowerCase();

                    }
                );


            if (
                filtered.length > 0
            ) {

                trains =
                    filtered;

            }

        }


        hideMessage(
            message
        );


        renderTrainResults(
            trains,
            results
        );


    } catch (error) {

        console.error(
            "❌ Train search error:",
            error
        );


        showMessage(
            message,
            `
            <div class="error-message">
                ❌ Unable to search trains.
                <br>
                <small>
                    Please check whether backend is running.
                </small>
            </div>
            `
        );

    }

}


/* =========================================================
   RENDER TRAIN RESULTS
   ========================================================= */

function renderTrainResults(
    trains,
    container
) {

    if (!container) {

        return;

    }


    container.innerHTML = "";


    const heading =
        document.createElement(
            "div"
        );


    heading.className =
        "results-heading";


    heading.innerHTML =
        `
        <h3>
            🚆 ${trains.length}
            Train${trains.length === 1 ? "" : "s"}
            Found
        </h3>
        `;


    container.appendChild(
        heading
    );


    trains.forEach(
        function (train) {

            const card =
                document.createElement(
                    "div"
                );


            card.className =
                "train-card";


            const name =
                escapeHTML(
                    train.name ||
                    "Unknown Train"
                );


            const number =
                escapeHTML(
                    train.train_number ||
                    train.number ||
                    "-"
                );


            const rating =
                train.rating ??
                "-";


            const departure =
                escapeHTML(
                    train.departure ||
                    "--:--"
                );


            const arrival =
                escapeHTML(
                    train.arrival ||
                    "--:--"
                );


            const duration =
                escapeHTML(
                    train.duration ||
                    "--"
                );


            const source =
                escapeHTML(
                    train.source ||
                    ""
                );


            const destination =
                escapeHTML(
                    train.destination ||
                    ""
                );


            const classType =
                escapeHTML(
                    train.class_type ||
                    "All Classes"
                );


            const seats =
                train.seats_available ??
                "-";


            const price =
                train.price ??
                "-";


            card.innerHTML = `

                <div class="train-header">

                    <div>

                        <h3>
                            ${name}
                        </h3>

                        <div class="train-number">
                            Train No: ${number}
                        </div>

                    </div>

                    <div class="rating">
                        ⭐ ${escapeHTML(rating)}
                    </div>

                </div>


                <div class="train-route">

                    <div class="time-block">

                        <strong>
                            ${departure}
                        </strong>

                        <span>
                            ${source}
                        </span>

                    </div>


                    <div class="duration">

                        <span>
                            ${duration}
                        </span>

                        <span>
                            →
                        </span>

                    </div>


                    <div class="time-block">

                        <strong>
                            ${arrival}
                        </strong>

                        <span>
                            ${destination}
                        </span>

                    </div>

                </div>


                <div class="train-details">

                    <span>
                        Class <strong>${classType}</strong>
                    </span>

                    <span>
                        Seats <strong>${seats}</strong>
                    </span>

                    <span>
                        Price <strong>₹${price}</strong>
                    </span>

                </div>


                <div class="train-actions">

                    <button
                        class="select-train-btn"
                        type="button"
                    >
                        🎫 Select Train
                    </button>

                </div>

            `;


            const selectButton =
                card.querySelector(
                    ".select-train-btn"
                );


            if (selectButton) {

                selectButton.addEventListener(
                    "click",
                    function () {

                        selectTrain(
                            train
                        );

                    }
                );

            }


            container.appendChild(
                card
            );

        }
    );

}


/* =========================================================
   SELECT TRAIN
   ========================================================= */

function selectTrain(train) {

    console.log(
        "🎫 Selected train:",
        train
    );


    const message =
        document.getElementById(
            "searchMessage"
        );


    showMessage(
        message,
        `
        <div class="success-message">

            ✅ Train selected:

            <strong>
                ${escapeHTML(
                    train.name ||
                    "Train"
                )}
            </strong>

            <br>

            Train No:
            ${escapeHTML(
                train.train_number ||
                "-"
            )}

        </div>
        `
    );

}


/* =========================================================
   AI RECOMMENDATION
   ========================================================= */

async function getAIRecommendation() {

    const source =
        getValue(
            "aiSource"
        );


    const destination =
        getValue(
            "aiDestination"
        );


    const sourceText =
        getValue(
            "aiSourceSearch"
        );


    const destinationText =
        getValue(
            "aiDestinationSearch"
        );


    const budget =
        getValue(
            "budget"
        );


    const preference =
        getValue(
            "preference"
        ) ||
        "best";


    const message =
        document.getElementById(
            "aiMessage"
        );


    const results =
        document.getElementById(
            "aiResults"
        );


    /* -----------------------------------------------------
       CLEAR
    ----------------------------------------------------- */

    if (message) {

        message.innerHTML =
            "";

    }


    if (results) {

        results.innerHTML =
            "";

    }


    /* -----------------------------------------------------
       VALIDATION
    ----------------------------------------------------- */

    if (!source) {

        showMessage(
            message,
            "❌ Please select an AI FROM station."
        );

        return;

    }


    if (!destination) {

        showMessage(
            message,
            "❌ Please select an AI TO station."
        );

        return;

    }


    if (
        source.toUpperCase() ===
        destination.toUpperCase()
    ) {

        showMessage(
            message,
            "❌ FROM and TO stations cannot be same."
        );

        return;

    }


    console.log(
        "🤖 AI REQUEST",
        {
            source,
            destination,
            sourceText,
            destinationText,
            budget,
            preference
        }
    );


    /* -----------------------------------------------------
       LOADING
    ----------------------------------------------------- */

    showMessage(
        message,
        "🤖 AI is finding the best train..."
    );


    try {

        const payload = {

            source:
                source,

            destination:
                destination,

            budget:
                budget
                    ? Number(budget)
                    : null,

            preference:
                preference

        };


        console.log(
            "📤 AI PAYLOAD:",
            payload
        );


        const response =
            await fetch(
                AI_API +
                "/recommend",
                {

                    method: "POST",

                    headers: {

                        "Content-Type":
                            "application/json"

                    },

                    body:
                        JSON.stringify(
                            payload
                        )

                }
            );


        console.log(
            "📡 AI status:",
            response.status
        );


        const data =
            await response.json();


        console.log(
            "📦 AI response:",
            data
        );


        if (
            !response.ok
        ) {

            throw new Error(
                data.message ||
                "AI API failed"
            );

        }


        if (
            data.success !== true
        ) {

            showMessage(
                message,
                `
                <div class="no-trains">

                    <h3>
                        🤖 No trains found
                    </h3>

                    <p>
                        ${escapeHTML(
                            data.message ||
                            "No suitable train found."
                        )}
                    </p>

                </div>
                `
            );

            return;

        }


        if (
            !Array.isArray(
                data.recommendations
            ) ||
            data.recommendations.length === 0
        ) {

            showMessage(
                message,
                "🤖 No recommended trains found."
            );

            return;

        }


        hideMessage(
            message
        );


        renderAIResults(
            data.recommendations,
            results,
            data.message
        );


    } catch (error) {

        console.error(
            "❌ AI recommendation error:",
            error
        );


        showMessage(
            message,
            `
            <div class="error-message">

                ❌ AI Recommendation failed.

                <br>

                <small>
                    ${escapeHTML(
                        error.message ||
                        "Please check backend."
                    )}
                </small>

            </div>
            `
        );

    }

}


/* =========================================================
   RENDER AI RESULTS
   ========================================================= */

function renderAIResults(
    recommendations,
    container,
    message
) {

    if (!container) {

        return;

    }


    container.innerHTML = "";


    const heading =
        document.createElement(
            "div"
        );


    heading.className =
        "results-heading";


    heading.innerHTML = `

        <h3>
            🤖 AI Recommendations
        </h3>

        <p>
            ${escapeHTML(
                message ||
                "Best trains selected for you."
            )}
        </p>

    `;


    container.appendChild(
        heading
    );


    recommendations.forEach(
        function (train, index) {

            const card =
                document.createElement(
                    "div"
                );


            card.className =
                "train-card ai-train-card";


            const name =
                escapeHTML(
                    train.name ||
                    "Unknown Train"
                );


            const number =
                escapeHTML(
                    train.train_number ||
                    "-"
                );


            const rating =
                train.rating ??
                "-";


            const departure =
                escapeHTML(
                    train.departure ||
                    "--:--"
                );


            const arrival =
                escapeHTML(
                    train.arrival ||
                    "--:--"
                );


            const duration =
                escapeHTML(
                    train.duration ||
                    "--"
                );


            const source =
                escapeHTML(
                    train.source ||
                    ""
                );


            const destination =
                escapeHTML(
                    train.destination ||
                    ""
                );


            const classType =
                escapeHTML(
                    train.class_type ||
                    "-"
                );


            const seats =
                train.seats_available ??
                "-";


            const price =
                train.price ??
                "-";


            const reason =
                escapeHTML(
                    train.ai_reason ||
                    "Recommended by AI."
                );


            card.innerHTML = `

                <div class="ai-rank">
                    #${index + 1}
                </div>


                <div class="train-header">

                    <div>

                        <h3>
                            ${name}
                        </h3>

                        <div class="train-number">
                            Train No: ${number}
                        </div>

                    </div>

                    <div class="rating">
                        ⭐ ${escapeHTML(rating)}
                    </div>

                </div>


                <div class="train-route">

                    <div class="time-block">

                        <strong>
                            ${departure}
                        </strong>

                        <span>
                            ${source}
                        </span>

                    </div>


                    <div class="duration">

                        <span>
                            ${duration}
                        </span>

                        <span>
                            →
                        </span>

                    </div>


                    <div class="time-block">

                        <strong>
                            ${arrival}
                        </strong>

                        <span>
                            ${destination}
                        </span>

                    </div>

                </div>


                <div class="train-details">

                    <span>
                        Class
                        <strong>
                            ${classType}
                        </strong>
                    </span>

                    <span>
                        Seats
                        <strong>
                            ${seats}
                        </strong>
                    </span>

                    <span>
                        Price
                        <strong>
                            ₹${price}
                        </strong>
                    </span>

                </div>


                <div class="ai-reason">

                    ✨
                    <strong>
                        Why AI recommends:
                    </strong>

                    <br>

                    ${reason}

                </div>


                <div class="train-actions">

                    <button
                        class="select-train-btn"
                        type="button"
                    >
                        🎫 Select Train
                    </button>

                </div>

            `;


            const button =
                card.querySelector(
                    ".select-train-btn"
                );


            if (button) {

                button.addEventListener(
                    "click",
                    function () {

                        selectTrain(
                            train
                        );

                    }
                );

            }


            container.appendChild(
                card
            );

        }
    );

}


/* =========================================================
   SWAP STATIONS
   ========================================================= */

function swapStations() {

    const sourceText =
        document.getElementById(
            "sourceSearch"
        );


    const destinationText =
        document.getElementById(
            "destinationSearch"
        );


    const source =
        document.getElementById(
            "source"
        );


    const destination =
        document.getElementById(
            "destination"
        );


    if (
        !sourceText ||
        !destinationText ||
        !source ||
        !destination
    ) {

        return;

    }


    const tempText =
        sourceText.value;


    sourceText.value =
        destinationText.value;


    destinationText.value =
        tempText;


    const tempCode =
        source.value;


    source.value =
        destination.value;


    destination.value =
        tempCode;


    console.log(
        "🔄 Stations swapped"
    );

}


/* =========================================================
   GET VALUE
   ========================================================= */

function getValue(id) {

    const element =
        document.getElementById(id);


    if (!element) {

        return "";

    }


    return String(
        element.value || ""
    ).trim();

}


/* =========================================================
   MESSAGE
   ========================================================= */

function showMessage(
    element,
    html
) {

    if (!element) {

        return;

    }


    element.innerHTML =
        html;

}


/* =========================================================
   HIDE MESSAGE
   ========================================================= */

function hideMessage(element) {

    if (!element) {

        return;

    }


    element.innerHTML =
        "";

}


/* =========================================================
   GLOBAL FUNCTIONS
   ========================================================= */

window.searchTrains =
    searchTrains;


window.getAIRecommendation =
    getAIRecommendation;


window.swapStations =
    swapStations;


console.log(
    "✅ RailAI JavaScript initialized"
);