<?php

// 01 Variable declaration & scope

$name = "Zignuts";      // no keyword; $ prefix is required
$count = 10;
const MAX_USERS = 100;  // compile-time constant
function greet() {
    $local = "hi";
    echo($local);      // function-scoped; globals are NOT visible
    // use global $name; would import it explicitly
}

echo($name);
echo("\n");
echo($count);
echo("\n");
echo(MAX_USERS);
echo("\n");
greet();
echo("\n");
echo("Hello");
echo("\n");

// 02 Data types & type coercion

$i = 42;                 // int
$f = 3.14;                // float
$s = "text";               // string
$b = true;                 // bool
$n = null;                 // null
$a = [1, 2, 3];            // array (list + map in one type)

var_dump("5" + 3);         // int(8)  - numeric strings coerce
var_dump("5" . 3);         // string(2) "53" - . is concat, not +
var_dump((int) "12abc");   // int(12) - leading digits parsed

// 03 String handling

$name = "Zignuts";
$greeting = "Hello, " . $name . "!";      // . concatenation
$greeting2 = "Hello, {$name}!";            // double-quoted interpolation
$heredoc = <<<EOT
Multi-line for $name
EOT;

echo($name);
echo("\n");
echo($greeting);
echo("\n");
echo($greeting2);
echo("\n");
echo($heredoc);
echo("\n");

echo(strtoupper($name));
echo("\n");       // "ZIGNUTS"
echo(strlen($name));            // 7
echo("\n");
echo(str_contains($name, "nu")); // true (PHP 8+)
echo("\n");
echo(trim("  hi  "));             // "hi"
echo("\n");
echo(implode(", ", ["a","b"]));    // "a, b" Joins elements of an array into a single string
echo("\n");


// 04 Functions
function add(int $a, int $b = 0): int {
    return $a + $b;
}
echo(add(5));
echo("\n");

function sum(int ...$nums): int {         // variadic : accept number of arguments
    return array_sum($nums);
}
echo(sum(5, 10, 15));
echo("\n");

$double = function (int $x): int {          // anonymous function
    return $x * 2;
};
echo($double(56));
echo("\n");

$factor = 3;
$scaled = function (int $x) use ($factor) {   // must capture explicitly
    return $x * $factor;
};
echo($scaled(45));
echo("\n");

$arrow = fn(int $x) => $x * 2;                 // arrow fn (PHP 7.4+, auto-captures)
echo($arrow(5));
echo("\n");

// 05 Loops
for ($i = 0; $i < 3; $i++) { echo $i; }
echo("\n");

$i = 0;
while ($i < 3) { echo $i++; }
echo("\n");

$items = ["a", "b", "c"];
foreach ($items as $item) { echo $item; }
echo("\n");

foreach ($items as $index => $item) { echo "$index:$item"; }
echo("\n");

// Generators - lazy iteration : yield keyword turns a function into a generator, allowing it to pause execution, return a single value, and resume from that exact point when the next value is requested
function counter($n) {
    for ($i = 1; $i <= $n; $i++) {
        yield $i * 2;
    }
}
foreach (counter(4) as $value) {
    echo $value . " ";
}
echo("\n");

// 06 Conditionals & pattern matching
$role = "editor";
if ($role === "admin") {
    echo "full access";
} elseif ($role === "editor") {
    echo "limited access";
} else {
    echo "read only";
}
echo("\n");

$status = "trial";
$label = match ($status) {          // PHP 8+ match: strict (===), returns a value
    "active", "trial" => "live",     // multiple values per arm
    "banned" => "blocked",
    default => "unknown",
};
echo($label);
echo("\n");

// 07 Arrays/lists & objects/dicts
$list = [1, 2, 3];                    // indexed array
$list[] = 4;                           // push
echo($list[2]);
echo("\n");

$res = array_map(fn($x) => $x * 2, $list);      // [2,4,6,8]
print_r($res);

$res = array_filter($list, fn($x) => $x % 2 === 0);
print_r($res);

$map = ["name" => "Zignuts", "role" => "TPM"];  // associative array - SAME type as $list
$map["team"] = 25; 
print_r($map);
echo("\n");                               // add key
foreach ($map as $key => $value) { echo($key); echo(" : "); echo($value); echo("\n"); }
echo("\n");

// 08 Classes & OOP basics
class User {
    public function __construct(
        public string $name,          // constructor property promotion (8.0+)
        private string $email,
        protected int $age = 18,
    ) {}

    public function greet(): string {
        return "Hi, {$this->name}. Your email is {$this->email}. Your age is {$this->age}";
    }

    private function auditLog(): void { /* internal only */ }
}

$u = new User("Zignuts", "d@zignuts.com");
echo $u->greet();
echo("\n");

// 09 Inheritance, interfaces, traits & mixins

interface Notifiable {
    public function notify(string $msg): void;
}

trait Loggable {                       /* horizontal code reuse */
    public function log(string $msg): void {
        echo "[LOG] $msg";
    }
}


class Employee /*(extends Person)*/ implements Notifiable {
    use Loggable;                        // "mix in" the trait's methods

    public function notify(string $msg): void {
        $this->log($msg);                  // parent::method() also available
    }
}

$e = new Employee();
$e->notify("Hello");
echo("\n");


// 10 Error Handling 

class InsufficientFundsException extends Exception {}

function withdraw(float $amount, float $balance): float {
    if ($amount > $balance) {
        throw new InsufficientFundsException("Not enough balance");
    }
    return $balance - $amount;
}

try {
    withdraw(500, 100);
} catch (InsufficientFundsException $e) {
    echo "Failed: " . $e->getMessage();
} catch (Throwable $e) {                // catches Errors AND Exceptions
    echo "Unexpected: " . $e->getMessage();
} finally {
    echo("\n");
    echo "Cleanup runs regardless";
}

// 11 Asynchronous & Concurrency Model

// Blocking I/O
function fetchUser(int $id): array {
    $response = file_get_contents(
        "https://dummyjson.com/products/$id"
    );

    return json_decode($response, true);
}

$response = fetchUser(1);
print_r($response);

// Cooperative Concurrency

$fiber = new Fiber(function (): void {
    echo "Fiber: Started\n";
    $value = Fiber::suspend("paused");
    echo "Fiber: Resumed with $value\n";
});
echo "Main: Before starting Fiber\n";
$result = $fiber->start();
echo "Main: Fiber returned: $result\n";
$fiber->resume("continue");
echo "Main: Execution completed\n";

// ReactPHP Async Operations

// require 'vendor/autoload.php';

// use React\EventLoop\Loop;

// echo "Program started\n";

// // Task A
// Loop::addTimer(2, function () {
//     echo "Task A completed\n";
// });

// // Task B
// Loop::addTimer(1, function () {
//     echo "Task B completed\n";
// });

// // Task C
// Loop::addTimer(3, function () {
//     echo "Task C completed\n";
// });

// echo "Other code is executing\n";

// // Start event loop
// Loop::run();

// echo "Program finished\n";

// Didn't Run but expected output is : Program started
// Other code is executing
// Task B completed
// Task A completed
// Task C completed
// Program finished

// Practical Building Blocks : 01 File Handling

// Read the whole file at once
$sourcepath = __DIR__ . "/../data.txt";
$destpath = __DIR__ . "/../out.txt";
$content = file_get_contents($sourcepath);
echo $content;
echo("\n");

// Write (overwrite) / append
file_put_contents($destpath, "hello\n", FILE_APPEND);
file_put_contents($destpath, "more\n", FILE_APPEND);

$content = file_get_contents(__DIR__ . "/../out.txt");
echo $content;

// Exists / delete
if (file_exists($destpath)) {
    unlink($destpath);
}

// Line-by-line (memory-efficient for big files)
$handle = fopen($sourcepath, "r");
while (($line = fgets($handle)) !== false) {
    echo $line;
    echo("\n");
}
fclose($handle);


// Practical Building Blocks : 02 Running Shell Commands

// Simple - returns output as a string
$output = shell_exec("ls -la");
echo($output);
echo("\n");

// More control - exit code + output lines
exec("ls -la", $outputLines, $exitCode);

// NEVER interpolate raw user input into a shell command -
// always escape it:
$filename = __DIR__ . "/../data.txt";
$safe = escapeshellarg($filename);
$output = shell_exec("cat $safe");
echo($output);
echo("\n");

// Practical Building Blocks : 03 JSON Handling and Parsing

$data = ["name" => "Zignuts", "role" => "TPM", "team" => 25];

$json = json_encode($data, JSON_PRETTY_PRINT);

$decoded = json_decode($json, true);   // true = assoc array, not stdClass
print_r($data);
echo("\n");

if (json_last_error() !== JSON_ERROR_NONE) {
    throw new RuntimeException(json_last_error_msg());
}
// json_encode/decode has NO built-in schema validation -
// wrong types silently pass through unless you check them yourself.

// Practical Building Blocks : 04 Common String Function

$s = "  hello world  ";
$old = "world";
$new = "PHP";
$needle = "hello";
$prefix = "hello";
$suffix = "world";
$n = 42;
$arr = ["PHP", "Python", "JavaScript"];

echo "Original: [$s]\n";

// 1. Length
echo "Length: " . strlen($s) . "\n";
// 2. Uppercase / lowercase
echo "Uppercase: " . strtoupper($s) . "\n";
echo "Lowercase: " . strtolower($s) . "\n";
// 3. Trim whitespace
echo "Trim: [" . trim($s) . "]\n";
// 4. Substring
echo "Substring: " . substr($s, 0, 5) . "\n";
// 5. Replace
echo "Replace: " . str_replace($old, $new, $s) . "\n";
// 6. Split
echo "Split: ";
print_r(explode(" ", trim($s)));
// 7. Join
echo "Join: " . implode(", ", $arr) . "\n";
// 8. Contains
echo "Contains: " . (str_contains($s, $needle) ? "true" : "false") . "\n";
// 9. Starts with / ends with
echo "Starts with: " . (str_starts_with(trim($s), $prefix) ? "true" : "false") . "\n";
echo "Ends with: " . (str_ends_with(trim($s), $suffix) ? "true" : "false") . "\n";
// 10. Index of
echo "Index: " . strpos($s, $needle) . "\n";
// 11. Pad
echo "Pad: [" . str_pad("PHP", 10, " ", STR_PAD_RIGHT) . "]\n";
// 12. Repeat
echo "Repeat: " . str_repeat("PHP ", 3) . "\n";
// 13. Format
echo "Formatted: " . sprintf("%05d", $n) . "\n";

// Practical Building Blocks : 04 Common Array Function

$a = [1, 2, 3, 4, 5, -2];
$b = [6, 7, 8];

echo "Original: ";
print_r($a);
// 1. Map
echo "Map: ";
print_r(array_map(fn($x) => $x * 2, $a));
// 2. Filter
echo "Filter: ";
print_r(array_values(array_filter($a, fn($x) => $x > 0)));
// 3. Reduce
$sum = array_reduce($a, fn($c, $x) => $c + $x, 0);
echo "Reduce (Sum): $sum\n";
// 4. Sort
$sorted = $a;
sort($sorted);
echo "Sort: ";
print_r($sorted);
// 5. Reverse
echo "Reverse: ";
print_r(array_reverse($a));
// 6. Merge
echo "Merge: ";
print_r(array_merge($a, $b));
// 7. Unique
echo "Unique: ";
print_r(array_unique([1, 2, 2, 3, 3, 4]));
// 8. Find first match
$found = null;
foreach ($a as $x) {
    if ($x > 2) {
        $found = $x;
        break;
    }
}
echo "Find: ";
var_dump($found);
// 9. Contains
echo "Contains 3: ";
var_dump(in_array(3, $a));
// 10. Length
echo "Length: " . count($a) . "\n";
// 11. Slice
echo "Slice: ";
print_r(array_slice($a, 0, 3));
// 12. Flatten one level
$nested = [[1, 2], [3, 4], [5, 6]];
echo "Flatten: ";
print_r(array_merge(...$nested));


?>
