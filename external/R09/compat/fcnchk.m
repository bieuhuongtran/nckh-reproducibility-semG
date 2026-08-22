function f = fcnchk(f, varargin)
% FCNCHK compatibility shim for the R09 reproduction study.
%
% This shim supports the semantics observed in BioPatRec's bundled
% NetLab 3.3.1 execution path, where fcnchk receives function names
% such as 'neterr' and 'netgrad', which are later invoked using feval.
%
% This file is not part of BioPatRec or NetLab.

if ischar(f) || isa(f, 'function_handle')
    return;
end

error('R09 compatibility fcnchk: unsupported function representation');
end
