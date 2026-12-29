<?php
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
function out($d, $c = 200) { http_response_code($c); echo json_encode($d, JSON_UNESCAPED_UNICODE); exit; }
$cfg = require __DIR__ . '/config.php';
$in = json_decode(file_get_contents('php://input'), true);
if (!is_array($in)) out(['error' => 'bad'], 400);
$role = $in['role'] ?? '';
$pass = (string)($in['pass'] ?? '');
if (!isset($cfg[$role]) || strpos($cfg[$role], 'CHANGE-ME') === 0 || strlen($cfg[$role]) < 8 || !hash_equals($cfg[$role], $pass)) { sleep(2); out(['error' => 'auth'], 401); }
$day = (string)($in['day'] ?? '');
if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', $day)) out(['error' => 'day'], 400);
// خط اول فایل، نمایش مستقیم اطلاعات را می‌بندد
$guard = "<?php exit; ?>\n";
$f = fopen(__DIR__ . '/data.php', 'c+');
if (!$f || !flock($f, LOCK_EX)) out(['error' => 'write'], 500);
$db = json_decode(substr(stream_get_contents($f), strlen($guard)), true) ?: [];
$d = $db[$day] ?? ['list' => [], 'st' => []];
$changed = false;
if ($role === 'secretary' && isset($in['list']) && is_array($in['list']) && $in['list'] !== $d['list']) { $d['list'] = $in['list']; $changed = true; }
if ($role === 'doctor' && isset($in['id'], $in['st']) && in_array($in['st'], [0, 1, 2], true)) { $d['st'][(string)$in['id']] = $in['st']; $changed = true; }
if ($changed) {
  $db[$day] = $d; ksort($db); $db = array_slice($db, -7, null, true);
  rewind($f); ftruncate($f, 0); fwrite($f, $guard . json_encode($db, JSON_UNESCAPED_UNICODE));
}
flock($f, LOCK_UN);
out(['list' => $d['list'], 'st' => (object)$d['st']]);
