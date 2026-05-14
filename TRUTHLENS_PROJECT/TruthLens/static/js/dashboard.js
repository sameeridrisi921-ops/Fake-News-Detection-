document.addEventListener("DOMContentLoaded", async () => {
  // ---------- Helpers ----------
  const safeNum = (x) => {
    const n = Number(x);
    return Number.isFinite(n) ? n : 0;
  };

  // ---------- Chart 1: Label Distribution (API based) ----------
  let stats = { Real: 0, Fake: 0, Uncertain: 0 };

  try {
    const res = await fetch("/api/dashboard_stats");
    
    if (res.ok) {
      const data = await res.json();
      stats.Real = safeNum(data.Real);
      stats.Fake = safeNum(data.Fake);
      stats.Uncertain = safeNum(data.Uncertain);
    }
  } catch (e) {
    // fallback: if api fails, compute from table
    stats = { Real: 0, Fake: 0, Uncertain: 0 };
    document.querySelectorAll(".pred-row").forEach((row) => {
      const label = (row.dataset.label || "").toLowerCase();
      if (label === "real") stats.Real += 1;
      else if (label === "fake") stats.Fake += 1;
      else stats.Uncertain += 1;
    });
  }

  const labelCtx = document.getElementById("labelChart");
  if (labelCtx) {
    new Chart(labelCtx, {
      type: "doughnut",
      data: {
        labels: ["Real", "Fake", "Uncertain"],
        datasets: [
          {
            data: [stats.Real, stats.Fake, stats.Uncertain],
            borderWidth: 2
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { position: "bottom" },
          tooltip: { enabled: true }
        },
        cutout: "62%"
      }
    });
  }

  // ---------- Chart 2: Claim vs Article Histogram (computed from table rows) ----------
  let typeCounts = { claim: 0, article: 0 };

  document.querySelectorAll(".pred-row").forEach((row) => {
    const t = (row.dataset.inputType || "article").toLowerCase();
    if (t === "claim") typeCounts.claim += 1;
    else typeCounts.article += 1;
  });

  const typeCtx = document.getElementById("typeChart");
  if (typeCtx) {
    new Chart(typeCtx, {
      type: "bar",
      data: {
        labels: ["Claim", "Article"],
        datasets: [
          {
            label: "Count",
            data: [typeCounts.claim, typeCounts.article],
            borderWidth: 1
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: { enabled: true }
        },
        scales: {
          y: {
            beginAtZero: true,
            ticks: { precision: 0 }
          }
        }
      }
    });
  }
});