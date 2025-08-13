<?php
//  ARITHMETIC OPERATOR + - / *
//  LOGICAL OPERATOR || && !
//  ASSIGNMENT OPERATOR =
//  TERNARY OPERATOR (IF AND ELSE => SHORTHAND) ? :
//  COMPARISON OPERATOR == != === !== > < >= <=
//  REMAINNDER OPERATOR %
//  INCREMENT OPERATOR ++
//  DECREMENT OPERATOR --

//  NULL COALESCING OPERATOR ?? (PHP 7.0+)
$num1 = 24;
$num2 = 38;
$sum = $num1 + $num2;
echo "Sum of $num1 and $num2 is $sum" . "<br />";
echo 6 % 2;

// ARRAY
$usernames = ["Dan", "Timi", "Emmanuel"];
echo $usernames[0];
echo count($usernames);
$usernames[1] = "Timilehin";
// echo $usernames;
print_r($usernames);
print_r("My name");

// for loop
// for ($i = 0; $i < count($usernames); $i++) {
//     $user = $usernames[$i];
//     echo $user . "<br />";
// }

// foreach
foreach ($usernames as $key => $user) {
    echo $user . "<br />";
}
// ASSOCIATED ARRAY 
// create a list of fruit and display them using the list tag
// $person ={
//     name: "Sam",
//     age: 20,
//     gender: "M"
// }
?>


<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.7/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-LN+7fdVzj6u52u30Kp6M/trliBMCMKTyK833zpbD+pXdCLuTusPj697FH4R/5mcr" crossorigin="anonymous">
    <title>Document</title>
</head>

<body>
    <?php include "components/navbar.html" ?>
    <div>
        <?php foreach ($usernames as $user) {
            echo "<h1 style='color: red;'>" . $user . "<h1/>";
        } ?>
    </div>
</body>

</html>