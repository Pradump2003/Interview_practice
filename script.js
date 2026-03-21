const prompt = require("prompt-sync")();
// let div = document.querySelector(".container");
// let h1 = document.createElement("h1");
// div.append(h1);
// h1.textContent = "Hello word";

// document.querySelector(".grandParent").addEventListener(
//   "click",
//   () => {
//     console.log("Grand Parent clicked");
//   },
//   true,
// );

// document.querySelector(".parent").addEventListener("click", () => {
//   console.log("Parent clicked");
// });

// document.querySelector(".child").addEventListener("click", () => {
//   console.log("Child clicked");
// });

//! closure
// const parent = () => {
//   let a = 10;
//   return (child = () => {
//     console.log(a);
//   });
// };

// x = parent()
// x()
// parent()();

//! curring
// function sum(a) {
//   return function (b) {
//     return function (c) {
//       return a + b + c;
//     };
//   };
// }

// console.log(sum(1)(2)(3));

// function getData(callback) {
//   callback("data recieved");
// }

// getData((data) => {
//   console.log(data);
// });

// let promise = new Promise((resolve, reject) => {
//   setTimeout(() => {
//     resolve("fetched data");
//   }, 1000);
// });

// promise
//   .then((data) => {
//     console.log(data);
//   })
//   .catch((err) => {
//     console.log(err);
//   });

// function fetchData() {
//   return new Promise((resolve, reject) => {
//     setTimeout(() => {
//       reject("fetched data");
//     }, 1000);
//   });
// }

// async function getData() {
//   try {
//     let data = await fetchData();
//     console.log(data);
//   } catch (error) {
//     console.log(error);
//   }
// }

// getData();

// const reverseString = (str) => {
//   let res = "";
//   for (let i = str.length - 1; i >= 0; i--) {
//     res += str[i];
//   }
//   return res;
// };

// str = "pradum"
// console.log(reverseString(str));

// const palindrome = (str1) => {
//   let str = str1.toLowerCase();
//   for (let i = 0, j = str.length - 1; i < j; i++, j--) {
//     if (str[i] != str[j]) {
//       return false;
//     }
//   }
//   return true;
// };

// let str = prompt("Enter a string: ");
// console.log(palindrome(str));

// const secondLargest = (arr) => {
//   let max = -Infinity;
//   let secondMax = -Infinity;
//   for (let i = 0; i < arr.length; i++) {
//     if (arr[i] > max) {
//       secondMax = max;
//       max = arr[i];
//     } else if (arr[i] != max && arr[i] > secondMax) {
//       secondMax = arr[i];
//     }
//   }
//   return secondMax;
// };

// const arr = [80, 80, 65, 51, 75, 36];
// console.log(secondLargest(arr));

// const removeDuplicate = (arr) => {
//   let obj = {};
//   let res = [];
//   for (let i = 0; i < arr.length; i++) {
//     if (!obj[arr[i]]) {
//       obj[arr[i]] = true;
//       res.push(arr[i]);
//     }
//   }

//   return res;
// };

// arr = [10, 10, 20, 20, 20, 30];
// console.log(removeDuplicate(arr));

// const anagram = (str1, str2) => {
//   if (str1.length != str2.length) {
//     return false;
//   }
//   let obj = {};
//   for (let i = 0; i < str1.length; i++) {
//     if (obj[str1[i]]) {
//       obj[str1[i]] += 1;
//     } else {
//       obj[str1[i]] = 1;
//     }
//   }

//   for (let i in str2) {
//     if (!obj[str2[i]] || obj[i] == 0) {
//       return false;
//     }
//     obj[i] -= 1;
//   }
//   return true;
// };

// let s1 = "silent";
// let s2 = "listen";
// console.log(anagram(s1, s2));

// const anagram = (s1, s2) => {
//   let str1 = s1.split("").sort().join("");
//   let str2 = s2.split("").sort().join("");
//   return str1 === str2;
// };

// let s1 = "silent";
// let s2 = "listen";
// console.log(anagram(s1, s2));

// let arr = [1, 2, [3, [4, [6]]], 5];
// console.log(arr.flat(Infinity));

// function debounce(fn, delay) {
//   let timer;
//   return function (...args) {
//     clearTimeout(timer);
//     timer = setTimeout(() => {
//       fn.apply(this, args);
//     }, delay);
//   };
// }

// debounce(search, 3000);

// function debounce(fn, delay) {
//   let timer;
//   return function (...args) {
//     clearTimeout(timer);
//     timer = setTimeout(() => {
//       fn.apply(this, args);
//     }, delay);
//   };
// }

// const person = { name: "Pradum" };

// function greet(age) {
//   console.log(this.name, age);
// }

// greet.call(person, 25);
// greet.apply(person, [25]);
// x = greet.bind(person, 25);
// x();
