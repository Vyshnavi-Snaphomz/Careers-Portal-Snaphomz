import mongoose from "mongoose";

const quizAttemptSchema = new mongoose.Schema({
  clerkUserId: { type: String, required: true },
  email: { type: String, required: true },
  score: { type: Number, required: true },
  date: { type: Date, default: Date.now }  
});

export default mongoose.model("QuizAttempt", quizAttemptSchema);
