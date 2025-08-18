<?php
session_start();
include "../database/database.php";
if (!isset($_SESSION['token']) || $_SESSION['token_expire'] < time()) {
    header("Location:../login.php?error=Your token has expired. Please login again.");
    exit();
}
