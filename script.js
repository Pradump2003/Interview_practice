let div = document.querySelector(".container");
let h1 = document.createElement("h1");
div.append(h1);
h1.textContent = "Hello word";

document.querySelector(".grandParent").addEventListener(
  "click",
  () => {
    console.log("Grand Parent clicked");
  },
  true,
);

document.querySelector(".parent").addEventListener("click", () => {
  console.log("Parent clicked");
});

document.querySelector(".child").addEventListener("click", () => {
  console.log("Child clicked");
});
