pkg load signal;
addpath(fullfile(pwd, 'funcs'));

subject = str2double(getenv('R02_SUBJECT'));
condition = getenv('R02_CONDITION');

sid = sprintf('%03d', subject);

output_dir = fullfile( ...
    getenv('R02_ATT'), condition, sid);

if strcmp(condition, 'across')

    train_dir = ['./data/' sid '-Session1Train/'];
    test_dir = ['./data/' sid '-Session2Test/'];

elseif strcmp(condition, 'rotated')

    train_dir = ['./data/' sid '-Session3Train/'];
    test_dir = ['./data/' sid '-Session3Test/'];

else
    error('Unknown condition');
end

fprintf('CONDITION=%s\n', condition);
fprintf('SUBJECT=%d\n', subject);
fprintf('TRAIN_DIR=%s\n', train_dir);
fprintf('TEST_DIR=%s\n', test_dir);
fprintf('NGRAM=5\n');
fprintf('TRAINING_TRIALS=10\n');
fprintf('CHANNELS=64\n');

rng_before = rng;

save('-mat7-binary', ...
    fullfile(output_dir, 'rng_before.mat'), ...
    'rng_before');

tic;

[out, correct, accs] = getacc( ...
    subject, 5, 10, 1:64, ...
    train_dir, test_dir);

elapsed = toc;

assert(numel(accs) >= 6);
assert(all(isfinite(accs(:))));
assert(all(accs(:) >= 0 & accs(:) <= 1));

fprintf('Elapsed_seconds=%.6f\n', elapsed);

fprintf('No_vote=%.8f%%\n', ...
    100*accs(1));

fprintf('Vote_1_1s=%.8f%%\n', ...
    100*accs(6));

fprintf('Valid_test_points=%d\n', ...
    sum(correct ~= -1));

for i = 1:numel(accs)
    fprintf('Vote_half_window=%d Accuracy=%.8f%%\n', ...
        i-1, 100*accs(i));
end

save('-mat7-binary', ...
    fullfile(output_dir, 'result.mat'), ...
    'out', 'correct', 'accs', 'elapsed');

fprintf('EXECUTION_SUCCESS=YES\n');

