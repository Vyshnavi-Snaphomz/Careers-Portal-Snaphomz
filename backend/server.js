import express from "express";
import mongoose from "mongoose";
import cors from "cors";
import dotenv from "dotenv";

import quizRoutes from "./routes/quiz.js";

dotenv.config();
const app = express();

app.use(cors());
app.use(express.json());
app.use("/api", quizRoutes);

// --- TEST ROUTES ---
app.get("/hello", (req, res) => {
  console.log("Hello route hit");
  res.send("Hello world");
});

app.get("/api/test", (req, res) => {
  console.log("API test route hit");
  res.json({ message: "Backend routes working!" });
});

// --- MongoDB connection ---
mongoose.connect(process.env.MONGO_URI)
  .then(() => {
    console.log("✅ MongoDB connected");
    app.listen(process.env.PORT || 5001, "0.0.0.0", () => {
      console.log(`🚀 Server running on port ${process.env.PORT || 5001}`);
    });
  })
  .catch(err => console.error("❌ MongoDB connection error:", err));
