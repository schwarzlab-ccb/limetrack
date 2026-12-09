// custom Sample Code
// if you need a custom Sample Code Field you can handle how it is displayed
// in the confirmation modal here

function customSampleCodeString(sample_code, sample_code_name, pair){
            
            if (pair[0].includes(sample_code_name.concat("_"))) {
                sample_code = sample_code.concat(pair[1].toString());

                if (
                  pair[0] != sample_code_name.concat("_3") &&
                  pair[0] != sample_code_name.concat("_6") &&
                  pair[0] != sample_code_name.concat("_7")
                ) {
                  sample_code = sample_code.concat("-");
                }

                return sample_code;
              } 
            }