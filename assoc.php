<?php
$cars = [
    ["name" => "Tesla", "color" => "Black", "year" => 2025, "price" => 50000],
    ["name" => "Lambo", "color" => "White", "year" => 2023, "price" => 350000],
    ["name" => "Bez", "color" => "Black", "year" => 2019, "price" => 10000],
    ["name" => "Rolls Royce", "color" => "Navy Blue", "year" => 2020, "price" => 40000],
    ["name" => "Toyota", "color" => "Red", "year" => 2021, "price" => 50050],
    ["name" => "Nissan", "color" => "Gray", "year" => 2016, "price" => 56000],
    ["name" => "Lexus", "color" => "Black", "Cyan" => 2012, "price" => 7000],
];
echo $car["year"];

$things = ["Onne", "Ttwo", "Three", "Four", "Five"];
echo $things[3];
echo "My name is Daniel and I am a \"software\" developer";
?>

<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>

<body>
    <?php
    echo "<h1>I just got a {$car[2]['color']} car of color $car[color] which cost $car[price]</h1>"
    ?>
</body>

</html>