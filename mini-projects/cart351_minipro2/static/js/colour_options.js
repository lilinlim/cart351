//background colour
//IMPORTANT not window onload function
document.addEventListener("DOMContentLoaded", function(){

    //finds all corresponding buttons
    let buttonColours = document.querySelectorAll(".button_colour");

    //making sure to find the hidden input
    let backgroundInput = document.querySelector("#backgroundColor");

    //looping each button
    buttonColours.forEach(function(button){

        //when button is clicked runs the function
        button.addEventListener("click", function(){
            //grabs the colour
            let colourSelected = button.dataset.colour;
            //changes the value
            backgroundInput.value = colourSelected;
            //debug to make sure it works
            console.log("selected:", backgroundInput.value);
        });
    });
});

//font colour - just had to change the variables
document.addEventListener("DOMContentLoaded", function(){

    //finds all corresponding buttons
    let buttonFontColours = document.querySelectorAll(".button_font");

    //making sure to find the hidden input
    let fontInput = document.querySelector("#fontColor");

    //looping each button
    buttonFontColours.forEach(function(button){

        //when button is clicked runs the function
        button.addEventListener("click", function(){
            //grabs the colour
            let colourFontSelected = button.dataset.colour;
            //changes the value
            fontInput.value = colourFontSelected;
            //debug to make sure it works
            console.log("selected:", fontInput.value);
        });
    });
});