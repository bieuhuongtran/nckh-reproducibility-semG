repo = fullfile(getenv('HOME'),'nckh_artifacts','R10_HDC_EMG');
cd(repo);

disp('===== R10-A01 HDC END-TO-END SMOKE =====');

load('dataset.mat');
ICRC;

learningFrac = 0.25;
downSampRate = 50;
D = 10000;
percision = 1;
cuttingAngle = 0.9;
N = 1;

[iMch,chAM] = initItemMemories(D,21);

[TS,L_TS] = downSampling(COMPLETE_1,LABEL_1,downSampRate);

[L_TR,TR] = genTrainData(TS,L_TS,learningFrac,'-------');

fprintf('DOWNSAMPLED_SAMPLES=%d\n',size(TS,1));
fprintf('TRAIN_SAMPLES=%d\n',size(TR,1));

tic;
[numpat,model] = hdctrain( ...
    L_TR,TR,iMch,chAM,D,N,percision,cuttingAngle);
train_time = toc;

disp('TRAINING_FINISHED');

tic;
[accExcTrnz,accuracy] = hdcpredict( ...
    L_TS,TS,model,iMch,chAM,D,N,percision);
test_time = toc;

fprintf('ACC_EXCLUDING_TRAINING=%.12f\n',accExcTrnz);
fprintf('HDC_ACCURACY=%.12f\n',accuracy);
fprintf('TRAIN_TIME_SEC=%.6f\n',train_time);
fprintf('TEST_TIME_SEC=%.6f\n',test_time);

assert(isfinite(accuracy));

disp('R10_A01_RESULT=PASS');
