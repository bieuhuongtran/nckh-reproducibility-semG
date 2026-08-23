repo = fullfile(getenv('HOME'),'nckh_artifacts','R10_HDC_EMG');
cd(repo);

disp('===== R10-A02 TINY END-TO-END =====');

try
    load('dataset.mat');
    ICRC;

    learningFrac = 0.25;
    downSampRate = 500;
    D = 10000;
    percision = 1;
    cuttingAngle = 0.9;
    N = 1;

    [iMch,chAM] = initItemMemories(D,21);

    [TS,L_TS] = downSampling( ...
        COMPLETE_1,LABEL_1,downSampRate);

    [L_TR,TR] = genTrainData( ...
        TS,L_TS,learningFrac,'-------');

    fprintf('TEST_SAMPLES=%d\n',size(TS,1));
    fprintf('TRAIN_SAMPLES=%d\n',size(TR,1));

    tic;
    [numpat,model] = hdctrain( ...
        L_TR,TR,iMch,chAM,D,N,percision,cuttingAngle);
    train_time = toc;

    fprintf('TRAINING_FINISHED_SEC=%.6f\n',train_time);
    fflush(stdout);

    tic;
    [accExcTrnz,accuracy] = hdcpredict( ...
        L_TS,TS,model,iMch,chAM,D,N,percision);
    test_time = toc;

    fprintf('PREDICTION_FINISHED_SEC=%.6f\n',test_time);
    fprintf('ACC_EXCLUDING_TRAINING=%.12f\n',accExcTrnz);
    fprintf('HDC_ACCURACY=%.12f\n',accuracy);

    assert(isfinite(accuracy));

    disp('R10_A02_RESULT=PASS');

catch err
    fprintf(2,'R10_A02_CAUGHT_ERROR=%s\n',err.message);

    for k=1:numel(err.stack)
        fprintf(2,'STACK=%s:%d\n', ...
            err.stack(k).name,err.stack(k).line);
    end

    exit(2);
end
