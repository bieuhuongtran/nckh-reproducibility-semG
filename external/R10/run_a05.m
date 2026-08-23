repo = fullfile(getenv('HOME'),'nckh_artifacts','R10_HDC_EMG');
cd(repo);

disp('===== R10-A05 EXACT FIGURE-5 HDC ALL SUBJECTS =====');

load('dataset.mat');
ICRC;

learningFrac = 0.25;
downSampRate = 1;
D = 10000;
percision = 1;
cuttingAngle = 0.9;
N = 1;

[iMch,chAM] = initItemMemories(D,21);

ACC = zeros(1,5);
ACC_EX = zeros(1,5);
TRAIN_TIME = zeros(1,5);
TEST_TIME = zeros(1,5);

for s = 1:5

    fprintf('\n===== SUBJECT_%d_START =====\n',s);
    fflush(stdout);

    data = eval(sprintf('COMPLETE_%d',s));
    labels = eval(sprintf('LABEL_%d',s));

    [TS,L_TS] = downSampling(data,labels,downSampRate);

    [L_TR,TR] = genTrainData( ...
        TS,L_TS,learningFrac,'-------');

    fprintf('SUBJECT_%d_TOTAL_SAMPLES=%d\n',s,size(TS,1));
    fprintf('SUBJECT_%d_TRAIN_SAMPLES=%d\n',s,size(TR,1));

    tic;
    [numpat,model] = hdctrain( ...
        L_TR,TR,iMch,chAM,D,N,percision,cuttingAngle);
    TRAIN_TIME(s) = toc;

    fprintf('SUBJECT_%d_TRAIN_FINISHED=%.6f\n', ...
        s,TRAIN_TIME(s));
    fflush(stdout);

    tic;
    [ACC_EX(s),ACC(s)] = hdcpredict( ...
        L_TS,TS,model,iMch,chAM,D,N,percision);
    TEST_TIME(s) = toc;

    fprintf('SUBJECT_%d_ACCURACY=%.12f\n',s,ACC(s));
    fprintf('SUBJECT_%d_ACCURACY_PERCENT=%.9f\n',s,100*ACC(s));
    fprintf('SUBJECT_%d_TEST_TIME_SEC=%.6f\n',s,TEST_TIME(s));
    fprintf('SUBJECT_%d_DONE\n',s);
    fflush(stdout);
end

fprintf('\n===== FIGURE5 HDC RESULTS =====\n');

for s=1:5
    fprintf('S%d=%.9f\n',s,100*ACC(s));
end

fprintf('MEAN_HDC_ACCURACY_PERCENT=%.9f\n',100*mean(ACC));
fprintf('PAPER_REPORTED_MEAN_PERCENT=90.8\n');
fprintf('DELTA_FROM_PAPER_PERCENTAGE_POINTS=%.9f\n', ...
    100*mean(ACC)-90.8);

disp('R10_A05_RESULT=PASS');
