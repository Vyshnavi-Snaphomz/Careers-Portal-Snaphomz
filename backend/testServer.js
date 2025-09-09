import express from "express";

const app = express();

app.get("/hello", (req, res) => {
  console.log("Hello route hit");
  res.send("Hello world");
});

app.listen(5000, () => {
  console.log("🚀 Test server running on port 5000");
});
