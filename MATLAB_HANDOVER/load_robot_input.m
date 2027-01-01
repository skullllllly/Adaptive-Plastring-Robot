clc;
clear;

fprintf('\n=== ADAPTIVE PLASTERING ROBOT ===\n');
fprintf('MATLAB DATA IMPORT\n\n');

baseFolder = fileparts(mfilename('fullpath'));

jsonPath = fullfile(baseFolder, 'robot_input.json');
csvPath  = fullfile(baseFolder, 'robot_input.csv');

assert(isfile(jsonPath), 'JSON file not found');
assert(isfile(csvPath), 'CSV file not found');

% Read JSON
raw = fileread(jsonPath);
data = jsondecode(raw);

assert(isfield(data, 'defects'), ...
    'Expected defects field is missing from JSON');

robotDefects = data.defects;

% Read CSV
robotTable = readtable(csvPath);

% Validate records
fprintf('JSON defects: %d\n', numel(robotDefects));
fprintf('CSV records: %d\n', height(robotTable));

assert(numel(robotDefects) == height(robotTable), ...
    'JSON and CSV record counts do not match');

% Display severity summary
if isfield(data, 'severity_summary')
    disp('Severity summary:');
    disp(data.severity_summary);
end

% Export variables to MATLAB workspace
assignin('base', 'robotData', data);
assignin('base', 'robotDefects', robotDefects);
assignin('base', 'robotTable', robotTable);

fprintf('\nData imported successfully!\n');
fprintf('Variables created:\n');
fprintf('robotData\nrobotDefects\nrobotTable\n');
fprintf('\nReady for MATLAB / Simulink integration.\n');
