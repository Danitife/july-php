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

if (isset($_POST['updateUser']) && isset($_GET['id'])) {
    $id = $_GET['id'];
    $query = "SELECT * FROM users WHERE id = '$id'";
    $result = mysqli_query($database, $query);
    $user = mysqli_fetch_assoc($result);
    session_start();
    $_SESSION['user'] = $user;
    header("Location: ../admin/updateUser.php");
}

if (isset($_POST['editUser'])) {
    // $id = $_GET['id'];
    $id = $_POST['id'];
    $first_name = $_POST['first_name'];
    $middle_name = $_POST['middle_name'];
    $last_name = $_POST['last_name'];
    $email = $_POST['email'];
    $dob = $_POST['dob'];
    $query = "UPDATE users SET first_name='$first_name', middle_name='$middle_name', last_name='$last_name', email='$email', dob='$dob' WHERE id='$id'";
    if (mysqli_query($database, $query)) {
        header("Location: ../admin/allUser.php?message=User updated successfully");
    } else {
        echo "Error updating record: " . mysqli_error($database);
    }
}

// SQL INJECTION => USE PREPARED STATEMENT
// SANITIZE OUR INPUTS
// curl
