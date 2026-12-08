
pkg load signal;

addpath(fullfile(pwd, 'funcs'));

fprintf('R02-A00 START\n');

fprintf('Octave version: %s\n', version);

fprintf('Subject: 1\n');
fprintf('Ngram: 5\n');
fprintf('Training trials: 10\n');
fprintf('Channels: 64\n');

tic;

[out, correct, accs] = getacc( ...
    1, ...
    5, ...
    10, ...
    [1:64], ...
    './data/001-Session1Train/', ...
    './data/001-Session1Test/');

elapsed = toc;

fprintf('\n===== CLASSIFICATION RESULTS =====\n');

fprintf('Elapsed_seconds=%.6f\n', elapsed);

fprintf('Output_count=%d\n', numel(out));

fprintf('Correct_count=%d\n', numel(correct));

fprintf('Accuracy_count=%d\n', numel(accs));

for i = 1:numel(accs)

    fprintf( ...
        'Vote_half_window=%d Accuracy=%.8f%%\n', ...
        i-1, 100*accs(i));

end

fprintf('No_voting_accuracy=%.8f%%\n', ...
    100*accs(1));

fprintf('Max_observed_accuracy=%.8f%%\n', ...
    100*max(accs));

fprintf('Final_window_accuracy=%.8f%%\n', ...
    100*accs(end));

output_file = fullfile( ...
    getenv('R02_OUTPUT_DIR'), ...
    'result.mat');

save('-mat7-binary', output_file, ...
    'out', 'correct', 'accs', 'elapsed');

assert(~isempty(accs));

assert(all(isfinite(accs(:))));

assert(all(accs(:) >= 0 & accs(:) <= 1));

fprintf('R02_A00_COMPLETED=YES\n');

