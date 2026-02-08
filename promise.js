const promise = new Promise((resolve, reject) => {
    setTimeout(() => {
        resolve("Promise resolved!");
    }, 2000);

});

promise.then((message) => {
    console.log(message); // "Promise resolved!" after 2 seconds
}
).catch((error) => {
    console.error(error);
}
);

// A Promise in JavaScript is an object representing the eventual completion 
// or failure of an asynchronous operation. It acts as a placeholder for a value that is initially unknown, 
// typically because the computation of its value is not yet complete.
// A Promise can be in one of three states:
// 1. Pending: The initial state, neither fulfilled nor rejected.
// 2. Fulfilled: The operation completed successfully, and the promise has a resolved value.
// 3. Rejected: The operation failed, and the promise has a reason for the failure (usually an error).
