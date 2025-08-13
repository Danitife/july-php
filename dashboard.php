<?php
session_start();
include "./database/database.php";
include "auth/authorizedUser.php";
include "auth/getUser.php"


?>

<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>

<body>
    <?php include "components/navbar.html"  ?>
    <form action="">
        <input type="file">
        <button type="submit">Upload</button>
    </form>
</body>

</html>