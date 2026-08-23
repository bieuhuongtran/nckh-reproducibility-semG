repo = fullfile(getenv('HOME'),'nckh_artifacts','R10_HDC_EMG');
cd(repo);

disp('===== R10-A07 BUNDLED LIBSVM MEX SMOKE =====');

fprintf('PWD=%s\n',pwd);
fprintf('svmtrain_exist=%d\n',exist('svmtrain','file'));
fprintf('svmpredict_exist=%d\n',exist('svmpredict','file'));
fprintf('svmtrain_path=%s\n',which('svmtrain'));
fprintf('svmpredict_path=%s\n',which('svmpredict'));

X = [
  0 0;
  0 1;
  1 0;
  1 1
];

Y = [1;1;2;2];

try
    disp('CALLING_SVMTRAIN');
    model = svmtrain(Y,X,'-c 1 -h 0');

    disp('SVMTRAIN_FINISHED');

    [pred,acc,dec] = svmpredict(Y,X,model);

    fprintf('SVM_ACCURACY_PERCENT=%.6f\n',acc(1));
    disp('R10_A07_RESULT=PASS');

catch err
    fprintf(2,'R10_A07_CAUGHT_ERROR=%s\n',err.message);

    for k=1:numel(err.stack)
        fprintf(2,'STACK=%s:%d\n', ...
            err.stack(k).name,err.stack(k).line);
    end

    exit(2);
end
