<?php
include "../database/database.php";
if (isset($_POST['delUser']) && isset($_GET['id'])) {
    $id = $_GET['id'];
    echo $id;
    $delete_query = "DELETE FROM users WHERE id = '$id'";
    if (mysqli_query($database, $delete_query)) {
        header("Location: ../admin/allUser.php?message=User deleted successfully");
    }
}
