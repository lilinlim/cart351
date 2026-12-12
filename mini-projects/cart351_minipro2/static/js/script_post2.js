window.onload = function () {
    //helps making sure the js is linked
    console.log("loaded script_post2.js");

    document
        .querySelector("#insertImage")
        .addEventListener("submit", async function (event) {
            //cancels the event if cancelable ?
            event.preventDefault();
            //making sure it's clicked
            console.log("post form clicked")

            //
            let form = document.querySelector("#insertImage");
            let data = new FormData(form);
            console.log(data);

            try {
                let res = await fetch("/conversion2Complete", {
                    method: "POST",
                    body: data,
                });

                let resJSON = await res.json();
                // shows the GIF
                document.querySelector("#result-image").innerHTML =
                    `<img src="${resJSON.imagePath}" />`;

                // gets ASCII frames
                let frames = resJSON.asciiFrames;

                // selects ASCII result container
                let resultContainer = document.querySelector("#result-container");

                // stops previous animation
                clearInterval(window.asciiAnimation);

                // starts at first frame
                let currentFrame = 0;

                // displays first ASCII frame
                resultContainer.innerHTML = "";
                let pre = document.createElement("pre");
                resultContainer.appendChild(pre);

                pre.textContent = frames[currentFrame];

                // animates ASCII frames
                window.asciiAnimation = setInterval(function () {

                    currentFrame++;

                    // loops back to first frame
                    if (currentFrame >= frames.length) {
                        currentFrame = 0;
                    }

                    // updates ASCII display
                    pre.textContent = frames[currentFrame];

                }, 100);
                
                console.log(resJSON);
            } catch (err) {
                console.log(err);
            }


        })
};