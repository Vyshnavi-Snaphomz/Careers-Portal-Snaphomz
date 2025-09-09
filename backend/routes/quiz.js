import express from "express";
import QuizAttempt from "../models/QuizAttempt.js";

const router = express.Router();

router.get("/eligibility/:clerkUserId", async (req, res) => {
  const { clerkUserId } = req.params;
  console.log("Checking eligibility for user:", clerkUserId); // <-- log

  try {
    const lastAttempt = await QuizAttempt.findOne({ clerkUserId }).sort({ date: -1 });
    console.log("Last attempt found:", lastAttempt);

    if (!lastAttempt) {
      console.log("First attempt → eligible");
      return res.json({ eligible: true, message: "You can take the quiz." });
    }

    if (lastAttempt.score < 60) {
      const lastDate = new Date(lastAttempt.date);
      const now = new Date();
      const nextEligibleDate = new Date(lastDate);
      nextEligibleDate.setMonth(nextEligibleDate.getMonth() + 1);

      if (now < nextEligibleDate) {
        console.log("Attempt blocked due to 1-month restriction");
        return res.json({
          eligible: false,
          message: `You scored less than 60. You can retry after ${nextEligibleDate.toLocaleDateString()}.`,
        });
      }
    }

    console.log("Eligible → passed last attempt or enough time passed");
    res.json({ eligible: true, message: "You can take the quiz." });

  } catch (err) {
    console.error("Eligibility check error:", err);
    res.status(500).json({ eligible: false, message: "Error checking eligibility - backend" });
  }
});




router.get("/test", (req, res) => {
  res.json({ message: "Backend routes working!" });
});

router.post("/attempt", async (req, res) => {
  const { clerkUserId, email, score } = req.body;

  try {
    // Create a new attempt record
    const attempt = new QuizAttempt({ clerkUserId, email, score });
    await attempt.save();

    res.json({ success: true });
  } catch (err) {
    console.error(err);
    res.status(500).json({ success: false, message: "Error saving attempt" });
  }
});

export default router;

