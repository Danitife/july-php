<?php
$database = mysqli_connect("localhost", "root", "root", "car_rental");

if (!$database) {
    echo "Not connected to database => " . mysqli_connect_error();
}
