<?php

// variable
// data types
// string methods
// numbers => int, float, numeric negative.... infinity
// boolean => true or false value
// operators => arithmetic, assignment, comparism, logical, string, array

$num = 5; // Assignment operator
//echo $num == 5; //Whenever there is a comparism operator, a boolean value is expected
//$num++; //Increment operator Arithmetic operator
// echo ++$num;
// echo false;

// $cond=  $num == 8 || $num == 6;
$cond=  $num != 6 && $num != 6;
echo($cond);

$username = "Daniel";
$password = "daniel123";

// echo $password != "daniel123" || $username != "Daniel"; False
// echo $password != "daniel123" || $username == "Daniel"; True
//echo $password != "daniel123" && $username == "Daniel"; //False

if($password != "daniel123" || $username != "Daniel"){
    echo "Cannot login";
}else{
    echo "You can login";
}

// Shorthand if

$animal = "Dog";
echo $password == "daniel123" || $username != "Daniel" ? "Bark" : "Meow";

$fav_food = ["Beans", "Yam", "Bread", "Rice"];
echo count($fav_food);
for($i=0; $i < count($fav_food); $i++){
    $el = $fav_food[$i];
    echo $el . "<br/>";
}

// Display the fav_food using the for each method
//
// Associative Array

// let user = {
//     name: "Daniel",
//     age: 3,
//     gender: "Male"
// }

$user = [
    ["name" => "Daniel", "age" => 5, "gender" => "Male", "is_adult" => true],
    ["name" => "Samuel", "age" => 5, "gender" => "Male", "is_adult" => false],
    ["name" => "Tunde", "age" => 5, "gender" => "Male", "is_adult" => true],
    ["name" => "Gbengulo", "age" => 5, "gender" => "Male", "is_adult" => false],
    ["name" => "Great", "age" => 5, "gender" => "Male", "is_adult" => true],
    ["name" => "Mitchel", "age" => 5, "gender" => "Male", "is_adult" => true],
    ["name" => "Kunle", "age" => 5, "gender" => "Male", "is_adult" => true]
];
echo $user['gender'] . "<br />";
echo $user['name'] . "<br />";
?>

<!DOCTYPE html>
<html>
    <head></head>
    <body>
        <h1>1.My favorite food is <?php echo $fav_food[0] ?></h1>
        <h1>2.My favorite food is <?php echo $fav_food[1] ?></h1>
        <?php
            if($fav_food[0] == "Rice"){
                echo "<h1> That is not my fav food </h1>";
            }else{
                echo "<h1> That is my fav food </h1>";
            }
        ?>
    </body>
</html>