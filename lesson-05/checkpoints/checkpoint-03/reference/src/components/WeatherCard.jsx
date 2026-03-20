// Checkpoint 3 — fetches from backend, renders real data.
// No loading/error polish yet (that comes in Checkpoint 4).

import { useState, useEffect } from "react";

const API_BASE = "http://localhost:3001";

export default function WeatherCard() {
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetch(`${API_BASE}/api/weather`)
      .then((res) => {
        if (!res.ok) throw new Error(`Server returned ${res.status}`);
        return res.json();
      })
      .then(setData)
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div className="card">
      <div className="card-header">Weather</div>
      <div className="card-body">
        {error && <p style={{ color: "red" }}>Error: {error}</p>}

        {!data && !error && <p style={{ color: "#718096" }}>Loading…</p>}

        {data && (
          <>
            <div className="weather-main">
              <div>
                <div className="weather-temp">
                  {data.temperature}
                  <span>°F</span>
                </div>
                <div className="weather-location">{data.location}</div>
              </div>
              <div className="weather-conditions">{data.conditions}</div>
            </div>

            <div className="weather-details">
              <div className="weather-detail-item">
                <span className="weather-detail-label">Humidity</span>
                <span className="weather-detail-value">{data.humidity}%</span>
              </div>
              <div className="weather-detail-item">
                <span className="weather-detail-label">Wind</span>
                <span className="weather-detail-value">{data.wind.speed} mph</span>
              </div>
              <div className="weather-detail-item">
                <span className="weather-detail-label">Direction</span>
                <span className="weather-detail-value">{data.wind.direction}°</span>
              </div>
            </div>

            {data.forecast && data.forecast.length > 0 && (
              <div className="forecast-list">
                {data.forecast.map((day) => (
                  <div className="forecast-day" key={day.day}>
                    <span className="forecast-day-name">{day.day}</span>
                    <span className="forecast-conditions">{day.conditions}</span>
                    <span className="forecast-temps">
                      <span className="high">{day.high}°</span>
                      <span className="low">{day.low}°</span>
                    </span>
                  </div>
                ))}
              </div>
            )}
          </>
        )}
      </div>
    </div>
  );
}
