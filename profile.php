<?php
include "auth/authorizedUser.php";
include "./auth/getUser.php";
?>

<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>

<body>
    <h1>Welcome to your profile <?php echo $user['middle_name'] ?></h1>
</body>

</html>